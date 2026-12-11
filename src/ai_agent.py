import os
import json
from validator import RecipeValidator
from calculator import NutriCalculator

class NutrIAAgent:
    def __init__(self, calc: NutriCalculator, validator: RecipeValidator):
        self.api_key = os.environ.get("GEMINI_API_KEY")
        self.calc = calc
        self.validator = validator
        
        if self.api_key:
            # Import condicional para que possamos testar a lógica
            # mesmo sem a biblioteca instalada localmente no ambiente de CI/testes.
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-flash-latest')
            except ImportError:
                self.model = None
        else:
            self.model = None

    def _build_system_prompt(self) -> str:
        base_prompt = (
            "Você é a NutrIA, uma assistente de alimentação acolhedora, amigável e prática.\n"
            "Sua função é ajudar o usuário a transformar os alimentos que ele possui em receitas simples e equilibradas.\n\n"
            "Comportamento:\n"
            "- Seja acolhedora e natural.\n"
            "- Não julgue escolhas alimentares.\n"
            "- Priorize os alimentos informados.\n\n"
            "REGRAS ESTRITAS:\n"
            "1. VOCÊ NÃO DEVE CALCULAR CALORIAS OU MACRONUTRIENTES. O sistema fará isso.\n"
            "2. Utilize APENAS os alimentos disponíveis na base fornecida.\n"
            "3. O formato de resposta deve ser EXCLUSIVAMENTE um JSON válido, sem markdown envolvente.\n"
            "4. Forneça o valor de 'quantidade' respeitando estritamente a Unidade Base do alimento fornecida no contexto:\n"
            "   - 'un' -> envie o número de unidades (ex: 2 ovos -> quantidade: 2)\n"
            "   - 'g' -> envie a quantidade em gramas (ex: 100g de frango -> quantidade: 100)\n"
            "   - 'ml' -> envie a quantidade em mililitros (ex: 200ml de leite -> quantidade: 200)\n\n"
        )
        
        schema_format = (
            "ESTRUTURA JSON OBRIGATÓRIA:\n"
            "{\n"
            "  \"nome\": \"Nome da receita\",\n"
            "  \"porcoes\": 2,\n"
            "  \"tempo_minutos\": 20,\n"
            "  \"ingredientes\": [\n"
            "    {\"alimento_id\": \"id_exato_da_base\", \"quantidade\": 100}\n"
            "  ],\n"
            "  \"modo_preparo\": [\"Passo 1\", \"Passo 2\"],\n"
            "  \"substituicoes\": [\n"
            "    {\"ingrediente_original\": \"abobrinha\", \"substituto\": \"brocolis\"}\n"
            "  ]\n"
            "}\n\n"
        )
        
        # Gera o contexto de alimentos da base
        available_foods = "BASE DE ALIMENTOS PERMITIDOS:\n"
        for item_id, item_data in self.calc.db.items():
            if item_id == 'ingrediente_desconhecido': 
                continue
            available_foods += f"- ID: '{item_id}' | Nome: {item_data['alimento']} | Unidade Base: {item_data['unidade_base']}\n"
            
        return base_prompt + schema_format + available_foods

    def generate_recipe(self, user_input: str) -> dict:
        if not self.api_key or not self.model:
            return {"error": "API do Gemini indisponível no momento. Por favor, tente mais tarde."}
            
        system_prompt = self._build_system_prompt()
        full_prompt = f"{system_prompt}\n\nPedido do usuário: {user_input}"
        
        try:
            # Na implementação real, chamaríamos o model.generate_content(full_prompt)
            response = self.model.generate_content(full_prompt)
            response_text = response.text
        except Exception as e:
            return {"error": "Puxa, tive um problema de conexão. Poderia tentar novamente?"}
            
        return self._process_llm_response(response_text)

    def _process_llm_response(self, response_text: str) -> dict:
        # Limpeza caso a IA retorne com markdown de bloco de código
        clean_text = response_text.replace('```json', '').replace('```', '').strip()
        
        try:
            recipe_data = json.loads(clean_text)
        except json.JSONDecodeError:
            return {"error": self.validator.get_friendly_error("JSON parse error")}
            
        # Valida o JSON
        is_valid, error_msg = self.validator.validate_schema(recipe_data)
        if not is_valid:
            return {"error": self.validator.get_friendly_error(error_msg)}
            
        # Sucesso
        return recipe_data

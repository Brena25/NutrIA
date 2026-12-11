from typing import Any, Dict, List, Tuple
from calculator import NutriCalculator

class RecipeValidator:
    def __init__(self, calc: NutriCalculator):
        self.calc = calc
        
    def validate_schema(self, recipe_data: Any) -> Tuple[bool, str]:
        if not isinstance(recipe_data, dict):
            return False, "A resposta não é um JSON válido em formato de dicionário."
        
        required_keys = ['nome', 'porcoes', 'tempo_minutos', 'ingredientes', 'modo_preparo', 'substituicoes']
        for key in required_keys:
            if key not in recipe_data:
                return False, f"Chave obrigatória ausente: '{key}'"
                
        # Validação de porções
        if not isinstance(recipe_data['porcoes'], (int, float)) or recipe_data['porcoes'] <= 0:
            return False, "O número de porções deve ser maior que zero."

        # Validação de ingredientes
        if not isinstance(recipe_data['ingredientes'], list) or len(recipe_data['ingredientes']) == 0:
            return False, "A receita deve conter pelo menos um ingrediente."
            
        for ing in recipe_data['ingredientes']:
            if not isinstance(ing, dict):
                return False, "Formato inválido de ingrediente (esperado dicionário)."
            if 'alimento_id' not in ing or 'quantidade' not in ing:
                return False, "Ingrediente faltando 'alimento_id' ou 'quantidade'."
            if not isinstance(ing['quantidade'], (int, float)) or ing['quantidade'] <= 0:
                return False, f"Quantidade inválida para o alimento '{ing.get('alimento_id', '?')}'. Deve ser maior que zero."
            
            # Validação na base
            if ing['alimento_id'] not in self.calc.db:
                return False, f"Alimento não encontrado na base de dados: '{ing['alimento_id']}'"

        # Validação modo de preparo
        if not isinstance(recipe_data['modo_preparo'], list):
            return False, "'modo_preparo' deve ser uma lista de passos."

        # Validação de substituições
        if not isinstance(recipe_data['substituicoes'], list):
            return False, "'substituicoes' deve ser uma lista."
        for sub in recipe_data['substituicoes']:
            if not isinstance(sub, dict) or 'ingrediente_original' not in sub or 'substituto' not in sub:
                return False, "Formato inválido de substituição. Deve conter 'ingrediente_original' e 'substituto'."

        return True, ""

    def get_friendly_error(self, internal_message: str) -> str:
        # Mapeia erros técnicos para mensagens amigáveis da NutrIA
        if "JSON" in internal_message or "formato" in internal_message.lower() or "chave" in internal_message.lower():
            return "Puxa, me confundi na hora de escrever a receita. Poderia tentar novamente?"
        if "Alimento não encontrado" in internal_message:
            return "Hmm, parece que acabei sugerindo um ingrediente que não temos na nossa base. Vamos tentar outra combinação?"
        if "Quantidade inválida" in internal_message or "porções" in internal_message.lower():
            return "As quantidades não ficaram certinhas nesta receita. Quer tentar de novo?"
        if "pelo menos um ingrediente" in internal_message:
            return "Não consegui montar uma receita com esses ingredientes. Que tal adicionarmos mais alguma coisa?"
        
        return "Tive um probleminha para processar sua receita. Vamos tentar novamente?"

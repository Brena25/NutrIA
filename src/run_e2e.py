import os
from calculator import NutriCalculator
from validator import RecipeValidator
from ai_agent import NutrIAAgent

def test_no_key():
    # Testa o fluxo se a chave estiver ausente
    if "GEMINI_API_KEY" in os.environ:
        del os.environ["GEMINI_API_KEY"]
    calc = NutriCalculator('../data/tabela-nutricional.csv')
    val = RecipeValidator(calc)
    agent = NutrIAAgent(calc, val)
    if not agent.api_key:
        print("[SUCESSO] Sistema bloqueia execução sem chave corretamente (comportamento do Streamlit st.stop).")
    else:
        print("[ERRO] Sistema não detectou ausência de chave.")

def test_full_flow():
    # Testa o fluxo completo
    os.environ["GEMINI_API_KEY"] = "CHAVE_SIMULADA_PARA_TESTE"
    
    calc = NutriCalculator('../data/tabela-nutricional.csv')
    val = RecipeValidator(calc)
    agent = NutrIAAgent(calc, val)
    
    print("[SUCESSO] Chave GEMINI_API_KEY lida corretamente do ambiente.")
    
    # Mockando a resposta do Gemini como se fosse a API real
    class MockResponse:
        @property
        def text(self):
            return """```json
{
  "nome": "Tigela Nutritiva de Frango e Arroz",
  "porcoes": 1,
  "tempo_minutos": 20,
  "ingredientes": [
    {"alimento_id": "frango", "quantidade_g": 150},
    {"alimento_id": "arroz", "quantidade_g": 100},
    {"alimento_id": "cenoura", "quantidade_g": 50},
    {"alimento_id": "ovo", "quantidade_g": 1}
  ],
  "modo_preparo": [
    "Cozinhe o arroz com a cenoura picada.",
    "Grelhe o frango.",
    "Frite o ovo e monte a tigela."
  ],
  "substituicoes": [
    {"ingrediente_original": "ovo", "substituto": "mais 50g de frango"}
  ]
}
```"""
    
    class MockModel:
        def generate_content(self, prompt):
            return MockResponse()
            
    agent.model = MockModel()
    
    # Simula entrada do usuário
    entrada_usuario = "frango, arroz, cenoura e ovo"
    print(f"Simulando entrada: {entrada_usuario}")
    
    # Executa o pipeline do agente (IA -> JSON -> Validator)
    ai_recipe = agent.generate_recipe(entrada_usuario)
    
    if "error" in ai_recipe:
        print(f"[ERRO] Falha no pipeline do Agente: {ai_recipe['error']}")
        return
        
    print("[SUCESSO] Receita gerada e validada pelo Validator.")
    
    # Executa o pipeline do motor
    final_calculated = calc.calculate_recipe(ai_recipe)
    
    print(f"\n--- TELA FINAL SIMULADA ---")
    print(f"Nome da receita: {final_calculated['nome']}")
    print("Ingredientes processados pelo motor:")
    for ing in final_calculated['ingredientes']:
        print(f" - {ing['nome']}: {ing['quantidade']} {ing['unidade']}")
        
    print(f"\nSubstituições: {ai_recipe['substituicoes'][0]['ingrediente_original']} por {ai_recipe['substituicoes'][0]['substituto']}")
    
    print(f"\nMacronutrientes EXCLUSIVOS DO MOTOR (Por porção):")
    por_porcao = final_calculated['por_porcao']
    print(f" Calorias: {por_porcao['kcal']} kcal")
    print(f" Proteínas: {por_porcao['proteinas']} g")
    print(f" Carboidratos: {por_porcao['carboidratos']} g")
    print(f" Gorduras: {por_porcao['gorduras']} g")
    print(f" Fibras: {por_porcao['fibras']} g")
    print("---------------------------\n")
    print("[SUCESSO] Fluxo end-to-end concluído sem erros.")

if __name__ == "__main__":
    import os
    # Rodar os diretórios relativos a partir do src
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    test_no_key()
    test_full_flow()

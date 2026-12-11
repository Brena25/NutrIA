import os
import json
from calculator import NutriCalculator
from validator import RecipeValidator
from ai_agent import NutrIAAgent

def run_pipeline(entrada_usuario):
    print(f"\n======================================")
    print(f"TESTANDO ENTRADA: '{entrada_usuario}'")
    print(f"======================================")
    
    calc = NutriCalculator('../data/tabela-nutricional.csv')
    val = RecipeValidator(calc)
    agent = NutrIAAgent(calc, val)
    
    if not agent.api_key:
        print("[ERRO] API KEY ausente!")
        return
        
    print("[1] Chamando Gemini...")
    
    try:
        # A API faz a chamada REAL.
        # Precisamos pegar o retorno de agent.generate_recipe()
        ai_recipe = agent.generate_recipe(entrada_usuario)
        
        if "error" in ai_recipe:
            print(f"[ERRO DO AGENTE/VALIDADOR]: {ai_recipe['error']}")
            return ai_recipe
            
        print("[SUCESSO] Receita gerada pelo Gemini e validada pelo Schema!")
        print(f"Nome da receita gerada pela IA: {ai_recipe['nome']}")
        print(f"JSON gerado não possui valores calóricos.")
        
        print("[2] Passando para o NutriCalculator...")
        final_calculated = calc.calculate_recipe(ai_recipe)
        
        print("\n--- RESULTADO DA INTERFACE ---")
        print(f"Nome da receita: {final_calculated['nome']}")
        print(f"Tempo de preparo: {ai_recipe.get('tempo_minutos', '?')} min")
        print(f"Porções: {final_calculated['porcoes']}")
        
        print("\nIngredientes:")
        for ing in final_calculated['ingredientes']:
            if 'error' in ing:
                print(f" - ❌ {ing['id']}: {ing['quantidade']} (Erro: {ing['error']})")
            else:
                print(f" - {ing['nome']}: {ing['quantidade']} {ing['unidade']}")
                
        print("\nModo de preparo:")
        for i, passo in enumerate(ai_recipe['modo_preparo'], 1):
            print(f" {i}. {passo}")
            
        if ai_recipe.get('substituicoes'):
            print("\nSubstituições:")
            for sub in ai_recipe['substituicoes']:
                print(f" - Trocar {sub['ingrediente_original']} por {sub['substituto']}")
        
        if final_calculated.get('is_incomplete', False):
            print("\n[AVISO DA INTERFACE]: O cálculo nutricional está incompleto (ingredientes faltando ou não cadastrados).")
        else:
            print("\nValores Nutricionais Calculados (Por porção):")
            por_porcao = final_calculated['por_porcao']
            print(f" Calorias: {por_porcao['kcal']} kcal")
            print(f" Proteínas: {por_porcao['proteinas']} g")
            print(f" Carboidratos: {por_porcao['carboidratos']} g")
            print(f" Gorduras: {por_porcao['gorduras']} g")
            print(f" Fibras: {por_porcao['fibras']} g")
            
        return final_calculated
        
    except Exception as e:
        print(f"[ERRO DE EXECUÇÃO]: {e}")
        return None

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    print("Iniciando testes reais com Gemini...\n")
    
    # Teste 1: Ingredientes normais
    run_pipeline("Tenho frango, arroz, cenoura e ovo.")
    
    # Teste 2: Ingredientes que não estão na base
    run_pipeline("picanha de dinossauro e poção mágica")

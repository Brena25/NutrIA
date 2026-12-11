import unittest
import os
import json
from calculator import NutriCalculator
from validator import RecipeValidator
from ai_agent import NutrIAAgent

class TestNutrIAAgentIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Configurar ambiente dummy para passar na inicialização sem erros reais
        os.environ["GEMINI_API_KEY"] = "dummy_key"
        csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'tabela-nutricional.csv')
        cls.calc = NutriCalculator(csv_path)
        cls.validator = RecipeValidator(cls.calc)
        cls.agent = NutrIAAgent(cls.calc, cls.validator)

    def test_valid_json_response(self):
        mock_response = json.dumps({
            "nome": "Frango com Batata Doce",
            "porcoes": 2,
            "tempo_minutos": 30,
            "ingredientes": [
                {"alimento_id": "frango", "quantidade": 300},
                {"alimento_id": "batata_doce", "quantidade": 200}
            ],
            "modo_preparo": ["Asse tudo"],
            "substituicoes": [{"ingrediente_original": "batata_doce", "substituto": "batata"}]
        })
        
        result = self.agent._process_llm_response(mock_response)
        self.assertNotIn("error", result)
        self.assertEqual(result["nome"], "Frango com Batata Doce")

    def test_invalid_json_format(self):
        mock_response = "Isto não é um JSON"
        result = self.agent._process_llm_response(mock_response)
        self.assertIn("error", result)
        self.assertIn("confundi", result["error"].lower())

    def test_nonexistent_food_id(self):
        mock_response = json.dumps({
            "nome": "Prato Falso",
            "porcoes": 1,
            "tempo_minutos": 10,
            "ingredientes": [
                {"alimento_id": "alimento_que_nao_existe", "quantidade": 100}
            ],
            "modo_preparo": ["Passo 1"],
            "substituicoes": []
        })
        result = self.agent._process_llm_response(mock_response)
        self.assertIn("error", result)
        self.assertIn("não temos na nossa base", result["error"].lower())

    def test_invalid_quantity(self):
        mock_response = json.dumps({
            "nome": "Prato Zero",
            "porcoes": 1,
            "tempo_minutos": 10,
            "ingredientes": [
                {"alimento_id": "arroz", "quantidade": 0} # Inválido
            ],
            "modo_preparo": ["Passo 1"],
            "substituicoes": []
        })
        result = self.agent._process_llm_response(mock_response)
        self.assertIn("error", result)
        self.assertIn("quantidades", result["error"].lower())

    def test_invalid_portions(self):
        mock_response = json.dumps({
            "nome": "Prato Falso",
            "porcoes": 0, # Inválido
            "tempo_minutos": 10,
            "ingredientes": [
                {"alimento_id": "arroz", "quantidade": 100}
            ],
            "modo_preparo": ["Passo 1"],
            "substituicoes": []
        })
        result = self.agent._process_llm_response(mock_response)
        self.assertIn("error", result)
        self.assertIn("quantidades não ficaram certinhas", result["error"].lower())

    def test_missing_required_keys(self):
        mock_response = json.dumps({
            "nome": "Prato Incompleto",
            "porcoes": 1,
            # Falta 'tempo_minutos', 'ingredientes', etc.
        })
        result = self.agent._process_llm_response(mock_response)
        self.assertIn("error", result)

    def test_reject_quantidade_g(self):
        mock_response = json.dumps({
            "nome": "Receita Antiga",
            "porcoes": 1,
            "tempo_minutos": 10,
            "ingredientes": [
                {"alimento_id": "arroz", "quantidade_g": 100} # Formato antigo rejeitado
            ],
            "modo_preparo": ["Passo 1"],
            "substituicoes": []
        })
        result = self.agent._process_llm_response(mock_response)
        self.assertIn("error", result)

    def test_egg_units(self):
        mock_response = json.dumps({
            "nome": "Omelete",
            "porcoes": 1,
            "tempo_minutos": 10,
            "ingredientes": [
                {"alimento_id": "ovo", "quantidade": 2}
            ],
            "modo_preparo": ["Bata os ovos", "Frite"],
            "substituicoes": []
        })
        result = self.agent._process_llm_response(mock_response)
        self.assertNotIn("error", result)
        
        calc_result = self.calc.calculate_recipe(result)
        self.assertFalse(calc_result.get("is_incomplete", False))
        
        # 2 ovos de 50g = 100g. 100g de ovo cru tem 143 kcal.
        # Vamos apenas checar se passou sem dar 100 ovos.
        self.assertEqual(calc_result["ingredientes"][0]["quantidade"], 2.0)
        self.assertEqual(calc_result["ingredientes"][0]["unidade"], "un")

    def test_milk_ml(self):
        mock_response = json.dumps({
            "nome": "Leite Quente",
            "porcoes": 1,
            "tempo_minutos": 5,
            "ingredientes": [
                {"alimento_id": "leite", "quantidade": 200}
            ],
            "modo_preparo": ["Aqueça o leite"],
            "substituicoes": []
        })
        result = self.agent._process_llm_response(mock_response)
        self.assertNotIn("error", result)
        
        calc_result = self.calc.calculate_recipe(result)
        self.assertEqual(calc_result["ingredientes"][0]["quantidade"], 200.0)
        self.assertEqual(calc_result["ingredientes"][0]["unidade"], "ml")

if __name__ == '__main__':
    unittest.main()

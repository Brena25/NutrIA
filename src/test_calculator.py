import unittest
import os
from calculator import NutriCalculator

class TestNutriCalculator(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Utiliza o CSV real que atualizamos na pasta data
        csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'tabela-nutricional.csv')
        cls.calc = NutriCalculator(csv_path)

    def test_single_ingredient(self):
        # 200g de arroz branco (130 kcal por 100g -> 260 kcal)
        res = self.calc.calculate_ingredient('arroz', 200)
        self.assertIsNotNone(res)
        self.assertNotIn('error', res)
        self.assertEqual(res['kcal'], 260.0)
        self.assertEqual(res['proteinas'], 5.0)
        self.assertEqual(res['carboidratos'], 56.2)
        
    def test_unit_conversion(self):
        # 2 ovos (1 un = 50g -> 100g total -> 143 kcal)
        res = self.calc.calculate_ingredient('ovo', 2)
        self.assertIsNotNone(res)
        self.assertNotIn('error', res)
        self.assertEqual(res['peso_g'], 100.0)
        self.assertEqual(res['kcal'], 143.0)

    def test_multiple_ingredients_recipe(self):
        recipe = {
            "nome": "Frango com Batata",
            "porcoes": 1,
            "ingredientes": [
                {"alimento_id": "frango", "quantidade": 150}, # 1.5 * 163 = 244.5 kcal
                {"alimento_id": "batata", "quantidade": 200}  # 2.0 * 52 = 104 kcal
            ]
        }
        res = self.calc.calculate_recipe(recipe)
        self.assertFalse(res['is_incomplete'])
        self.assertEqual(res['totais']['kcal'], 348.5)
        self.assertEqual(res['por_porcao']['kcal'], 348.5)

    def test_division_by_portions(self):
        recipe = {
            "nome": "Frango com Batata Familia",
            "porcoes": 4,
            "ingredientes": [
                {"alimento_id": "frango", "quantidade": 600}, # 6 * 163 = 978 kcal
                {"alimento_id": "batata", "quantidade": 800}  # 8 * 52 = 416 kcal
            ]
        }
        res = self.calc.calculate_recipe(recipe)
        self.assertFalse(res['is_incomplete'])
        self.assertEqual(res['totais']['kcal'], 1394.0)
        # 1394 / 4 = 348.5
        self.assertEqual(res['por_porcao']['kcal'], 348.5)

    def test_nonexistent_food(self):
        res = self.calc.calculate_ingredient('picanha_de_dinossauro', 100)
        self.assertIsNone(res)
        
        recipe = {
            "nome": "Prato Misterioso",
            "porcoes": 1,
            "ingredientes": [
                {"alimento_id": "picanha_de_dinossauro", "quantidade": 100}
            ]
        }
        res_recipe = self.calc.calculate_recipe(recipe)
        self.assertTrue(res_recipe['is_incomplete'])
        self.assertNotIn('totais', res_recipe)
        self.assertEqual(res_recipe['ingredientes'][0]['error'], 'Alimento não encontrado na base')

    def test_missing_nutritional_data(self):
        # A base tem um id "ingrediente_desconhecido" com valores vazios
        res = self.calc.calculate_ingredient('ingrediente_desconhecido', 100)
        self.assertIsNotNone(res)
        self.assertIn('error', res)
        self.assertEqual(res['error'], 'Dados nutricionais ausentes')

    def test_invalid_portions(self):
        recipe = {
            "nome": "Zero",
            "porcoes": 0,
            "ingredientes": [{"alimento_id": "frango", "quantidade": 100}]
        }
        with self.assertRaises(ValueError):
            self.calc.calculate_recipe(recipe)

if __name__ == '__main__':
    unittest.main()

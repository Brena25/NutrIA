import csv
from pathlib import Path
from typing import Dict, List, Optional, Union

class NutriCalculator:
    def __init__(self, csv_path: str):
        self.db = self._load_csv(csv_path)

    def _load_csv(self, csv_path: str) -> Dict[str, dict]:
        db = {}
        with open(csv_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                db[row['id']] = row
        return db

    def calculate_ingredient(self, alimento_id: str, quantidade: float) -> Optional[Dict[str, Union[str, float]]]:
        if alimento_id not in self.db:
            return None
        
        item = self.db[alimento_id]
        
        # Check if nutritional data is missing
        if not item['kcal_100g']:
            return {
                'id': alimento_id,
                'nome': item['alimento'],
                'quantidade': quantidade,
                'unidade': item['unidade_base'],
                'error': 'Dados nutricionais ausentes'
            }

        unidade = item['unidade_base']
        peso_g = quantidade
        
        if unidade == 'un':
            if not item['peso_unidade_g']:
                return {
                    'id': alimento_id,
                    'nome': item['alimento'],
                    'quantidade': quantidade,
                    'unidade': unidade,
                    'error': 'Peso da unidade ausente'
                }
            peso_g = quantidade * float(item['peso_unidade_g'])

        multiplier = peso_g / 100.0

        return {
            'id': alimento_id,
            'nome': item['alimento'],
            'quantidade': quantidade,
            'unidade': unidade,
            'peso_g': peso_g,
            'kcal': round(float(item['kcal_100g']) * multiplier, 2),
            'proteinas': round(float(item['proteina_g_100g']) * multiplier, 2),
            'carboidratos': round(float(item['carboidrato_g_100g']) * multiplier, 2),
            'gorduras': round(float(item['gordura_g_100g']) * multiplier, 2),
            'fibras': round(float(item['fibra_g_100g']) * multiplier, 2)
        }

    def calculate_recipe(self, recipe: dict) -> dict:
        porcoes = recipe.get('porcoes', 1)
        if porcoes <= 0:
            raise ValueError("O número de porções deve ser maior que zero.")

        ingredientes_calculados = []
        totais = {'kcal': 0.0, 'proteinas': 0.0, 'carboidratos': 0.0, 'gorduras': 0.0, 'fibras': 0.0}
        
        is_incomplete = False
        missing_ingredients = []

        for ing in recipe.get('ingredientes', []):
            calc = self.calculate_ingredient(ing['alimento_id'], ing['quantidade'])
            if calc is None:
                is_incomplete = True
                missing_ingredients.append(ing['alimento_id'])
                ingredientes_calculados.append({
                    'id': ing['alimento_id'],
                    'quantidade': ing['quantidade'],
                    'error': 'Alimento não encontrado na base'
                })
            elif 'error' in calc:
                is_incomplete = True
                missing_ingredients.append(ing['alimento_id'])
                ingredientes_calculados.append(calc)
            else:
                ingredientes_calculados.append(calc)
                for key in totais.keys():
                    totais[key] += calc[key]

        if is_incomplete:
            return {
                'nome': recipe.get('nome', 'Receita'),
                'porcoes': porcoes,
                'ingredientes': ingredientes_calculados,
                'is_incomplete': True,
                'missing_ingredients': missing_ingredients,
                'message': 'Cálculo nutricional incompleto devido à falta de dados para alguns ingredientes.'
            }

        # Dividir por porcoes
        por_porcao = {k: round(v / porcoes, 2) for k, v in totais.items()}

        return {
            'nome': recipe.get('nome', 'Receita'),
            'porcoes': porcoes,
            'ingredientes': ingredientes_calculados,
            'totais': {k: round(v, 2) for k, v in totais.items()},
            'por_porcao': por_porcao,
            'is_incomplete': False
        }

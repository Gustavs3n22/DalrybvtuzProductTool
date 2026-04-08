import pandas as pd

def calculate_combined_nutrition(product_list, csv_path='models/products_simplified.csv'):
    """
    Рассчитывает суммарную пищевую ценность набора продуктов.
    
    Аргументы:
        product_list (list): Список словарей вида {"name": "Фарш минтая", "weight_g": 150}
        csv_path (str): Путь к CSV-файлу с данными о продуктах
    
    Возвращает:
        dict: Словарь с ключами:
            - 'total_calories'
            - 'total_protein'
            - 'total_fat'
            - 'total_carbs'
            - 'vitamins' (множество)
            - 'minerals' (множество)
    """
    # Загружаем базу продуктов
    try:
        df = pd.read_csv(csv_path, sep=',', quotechar='"', skipinitialspace=True)
    except FileNotFoundError:
        raise FileNotFoundError(f"Файл {csv_path} не найден.")
    
    # Нормализуем названия для поиска
    df['Продукт'] = df['Продукт'].str.strip()
    product_db = df.set_index('Продукт').to_dict('index')
    
    # Инициализируем итоговые значения
    total_calories = 0.0
    total_protein = 0.0
    total_fat = 0.0
    total_carbs = 0.0
    all_vitamins = set()
    all_minerals = set()
    
    # Обрабатываем каждый продукт в списке
    for item in product_list:
        name = item['name'].strip()
        weight = float(item['weight_g'])
        
        if name not in product_db:
            print(f"⚠️ Продукт '{name}' не найден в базе. Пропускаем.")
            continue
        
        prod = product_db[name]
        
        # Преобразуем строковые значения в числа (замена запятых на точки)
        def parse_value(val):
            if pd.isna(val) or val == '~':
                return 0.0
            return float(str(val).replace(',', '.'))
        
        calories_per_100g = parse_value(prod['Калорийность (ккал)'])
        protein_per_100g = parse_value(prod['Белки (г)'])
        fat_per_100g = parse_value(prod['Жиры (г)'])
        carbs_per_100g = parse_value(prod['Углеводы (г)'])
        
        # Рассчитываем пропорционально весу
        factor = weight / 100.0
        total_calories += calories_per_100g * factor
        total_protein += protein_per_100g * factor
        total_fat += fat_per_100g * factor
        total_carbs += carbs_per_100g * factor
        
        # Собираем витамины и минералы (даже если их доля мала)
        vitamins_str = str(prod.get('Ключевые витамины', '')).strip()
        minerals_str = str(prod.get('Ключевые минералы', '')).strip()
        
        if vitamins_str and vitamins_str != 'nan':
            all_vitamins.update(v.strip() for v in vitamins_str.split(',') if v.strip())
        if minerals_str and minerals_str != 'nan':
            all_minerals.update(m.strip() for m in minerals_str.split(',') if m.strip())
    
    return {
        'total_calories': round(total_calories, 2),
        'total_protein': round(total_protein, 2),
        'total_fat': round(total_fat, 2),
        'total_carbs': round(total_carbs, 2),
        'vitamins': sorted(all_vitamins),
        'minerals': sorted(all_minerals)
    }

# if __name__ == "__main__":
#     my_meal = [
#         {"name": "Фарш минтая", "weight_g": 120},
#         {"name": "Хлеб", "weight_g": 50},
#         {"name": "Лук репчатый", "weight_g": 20}
#     ]
    
#     result = calculate_combined_nutrition(my_meal)
    
#     print("Итоговый состав блюда:")
#     print(f"Калории: {result['total_calories']} ккал")
#     print(f"Белки:   {result['total_protein']} г")
#     print(f"Жиры:    {result['total_fat']} г")
#     print(f"Углеводы:{result['total_carbs']} г")
#     print(f"\nВитамины: {', '.join(result['vitamins'])}")
#     print(f"Минералы: {', '.join(result['minerals'])}")
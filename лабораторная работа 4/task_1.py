import json


def task() -> float:
    # Открываем файл и загружаем данные
    with open('input.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    total = 0.0
    for item in data:
        # Проверяем, что item — это словарь и что он содержит нужные ключи
        if isinstance(item, dict):
            score = item.get('score', 0)
            weight = item.get('weight', 0)
            total += score * weight

    # Возвращаем сумму, округлённую до 3 знаков
    return round(total, 3)


print(task())
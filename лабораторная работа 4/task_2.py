import csv
import json

INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task(delimiter=',', line_separator='n') -> None:
    # Читаем содержимое CSV файла
    with open(INPUT_FILENAME, 'r', encoding='utf-8') as csvfile:
        # Используем csv.DictReader для автоматического получения ключей из первой строки
        reader = csv.DictReader(csvfile, delimiter=delimiter)
        data = list(reader)

    # Сериализуем данные в JSON с отступами, чтобы было читаемо
    with open(OUTPUT_FILENAME, 'w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, indent=4)


if __name__ == '__main__':
    # Вызов функции без параметров использует по умолчанию запятые и новые строки
    task()
    # Вывод содержимого json файла для проверки
    with open(OUTPUT_FILENAME, 'r', encoding='utf-8') as output_f:
        for line in output_f:
            print(line, end="")

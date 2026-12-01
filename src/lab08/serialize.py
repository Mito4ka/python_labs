import json
from pathlib import Path
from src.lab08.models import student_to_dict, student_from_dict, format_student

def students_to_json(students: list[dict], path: str | Path) -> None:
    '''
    Запись списка студентов в .json файл.
    '''
    data = [student_to_dict(s) for s in students]
    final_path = Path(path)
    if final_path.suffix != '.json': 
        raise ValueError('Файл для результата должен быть в формате ".json"')
    final_path.parent.mkdir(parents=True, exist_ok=True)

    with open(final_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def students_from_json(path: str | Path) -> list[dict]:
    """Чтение и валидация списка студентов из .json файла (политика strict)."""
    final_path = Path(path)
    if final_path.suffix != ".json":
        raise ValueError('Входной файл должен быть в формате ".json"')

    with open(final_path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    if not isinstance(raw_data, list):
        raise ValueError("Корневой элемент JSON должен быть списком (массивом)")

    result = []
    for i, item in enumerate(raw_data):
        try:
            result.append(student_from_dict(item))
        except ValueError as e:
            raise ValueError(f"Ошибка в записи #{i}: {e}") from e

    return result


if __name__ == "__main__":
    print("=== 1. Обработка data/lab08/students_input.json ===")
    students = students_from_json("data/lab08/students_input.json")
    for s in students:
        print(" ", format_student(s))

    students_to_json(students, "data/lab08/students_output.json")
    print("Сохранено в data/lab08/students_output.json\n")

    print("=== 2. Обработка data/lab08/students_bad.json ===")
    try:
        students_from_json("data/lab08/students_bad.json")
    except ValueError as err:
        print("Перехвачена ошибка валидации:", err)

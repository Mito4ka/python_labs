import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS


def ensure_storage(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    if not path.exists():
         path.write_text(",".join(HEADER) + "\n", encoding="utf-8")  

def load_students(path):
    ensure_storage(path)
    rows = []
    with open(path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(HEADER):
            raise ValueError("Некорректный заголовок CSV-файла")
        for row in reader:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("Некорректное количество колонок в строке CSV")
            try:
                row["gpa"] = float(row["gpa"])
            except ValueError as err:
                raise ValueError(f"Некорректное значение gpa: {row['gpa']!r}") from err
            rows.append(student_from_dict(row))
    return rows


def save_students(path, students):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, mode="w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(students)



    # TODO: реализовать сортировку по sort_by
def list_students(path, sort_by=None):
    rows = load_students(path)
    if sort_by is None:
        return rows
    if sort_by == "fio":
        return sorted(rows, key=lambda r: r["fio"])
    if sort_by == "gpa":
        return sorted(rows, key=lambda r: r["gpa"])
    raise ValueError(f"Неизвестное поле сортировки: {sort_by}")



def add_student(path, student):
    # TODO: validate_student, затем load → append → save
    validate_student(student)
    student = student_from_dict(student)
    rows = load_students(path)
    for st in rows:
        if student["fio"] == st["fio"]:
            raise ValueError("Студент с таким ФИО уже существует")
    rows.append(student)
    save_students(path, rows)
    

def find_students(path, substr):
    rows = load_students(path)
    # TODO: без учёта регистра
    return [r for r in rows if substr.lower() in r["fio"].lower()]


def remove_student(path, fio):
    rows = load_students(path)
    removed_count = 0
    # TODO: удалить ВСЕ вхождения и вернуть их количество
    for i, r in reversed(list(enumerate(rows))):
        if r["fio"] == fio:
            rows.pop(i)
            removed_count += 1
    if removed_count > 0:
        save_students(path, rows)
    return removed_count
#здесь reversed — Чтобы при вызове pop(i) не сдвигались индексы ещё не проверенных элементов списка


def update_student(path, fio, **fields):
    for key in fields:
        if key not in HEADER:
            raise KeyError(f"Неизвестное поле для обновления: {key}")

    rows = load_students(path)
    for i, r in enumerate(rows):
        if r["fio"] == fio:
            updated = student_from_dict({**r, **fields})
            rows[i] = updated
            save_students(path, rows)
            return True

    return False













    
#1. **fields собирает все переданные именованные аргументы (например, gpa=4.9, group="БИВТ-26-2") в словарь. Сначала мы проверяем, что среди них нет опечаток вроде age=20 — иначе сразу бросаем KeyError.
#2. {**r, **fields} создаёт новый словарь на основе старой записи r, перезаписывая только переданные поля. Затем student_from_dict(...) сразу прогоняет обновлённый словарь через полную валидацию из ЛР8. Если новое значение gpa окажется кривым (например, 6.0), выбросится ValueError, и файл не перезапишется.
#3. По условию обновляется только первая найденная запись, поэтому после save_students мы сразу делаем return True.

# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI
# Задание A. Реализовать функции хранилища и CRUD (group.py)
``` python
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



    # реализовать сортировку по sort_by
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
    #  validate_student, затем load → append → save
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
    #  без учёта регистра
    return [r for r in rows if substr.lower() in r["fio"].lower()]


def remove_student(path, fio):
    rows = load_students(path)
    removed_count = 0

    for i, r in reversed(list(enumerate(rows))):
        if r["fio"] == fio:
            rows.pop(i)
            removed_count += 1
    if removed_count > 0:
        save_students(path, rows)
    return removed_count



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
``` 
# Задание B. Реализовать CLI (cli_students.py)

``` python
import argparse
import sys

from src.lab08.models import format_student
from src.lab09.group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    update_student,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CLI-утилита для управления базой студентов (CSV)"
    )
    parser.add_argument(
        "--db",
        default="data/lab09/students.csv",
        help="Путь к CSV-файлу хранилища (по умолчанию: data/lab09/students.csv)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Команда add
    p_add = subparsers.add_parser("add", help="Добавить нового студента")
    p_add.add_argument("--fio", required=True, help="ФИО студента")
    p_add.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
    p_add.add_argument("--group", required=True, help="Учебная группа")
    p_add.add_argument("--gpa", required=True, type=float, help="Средний балл (0.0 - 5.0)")

    # Команда list
    p_list = subparsers.add_parser("list", help="Вывести список студентов")
    p_list.add_argument(
        "--sort",
        choices=["fio", "gpa"],
        default=None,
        help="Поле сортировки (fio или gpa)",
    )

    # Команда find
    p_find = subparsers.add_parser("find", help="Найти студентов по подстроке в ФИО")
    p_find.add_argument("--q", required=True, help="Подстрока для поиска")

    # Команда remove
    p_remove = subparsers.add_parser("remove", help="Удалить студента по точному ФИО")
    p_remove.add_argument("--fio", required=True, help="Точное ФИО студента")

    # Команда update
    p_update = subparsers.add_parser("update", help="Обновить данные студента")
    p_update.add_argument("--fio", required=True, help="Точное ФИО студента")
    p_update.add_argument("--birthdate", default=None, help="Новая дата рождения")
    p_update.add_argument("--group", default=None, help="Новая группа")
    p_update.add_argument("--gpa", type=float, default=None, help="Новый средний балл")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "add":
            student = {
                "fio": args.fio,
                "birthdate": args.birthdate,
                "group": args.group,
                "gpa": args.gpa,
            }
            add_student(args.db, student)
            print(f"Студент добавлен: {format_student(student)}")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("Список студентов пуст.")
            for s in students:
                print(format_student(s))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if not students:
                print("Ничего не найдено.")
            for s in students:
                print(format_student(s))

        elif args.command == "remove":
            count = remove_student(args.db, args.fio)
            print(f"Удалено записей: {count}")

        elif args.command == "update":
            fields = {
                k: v
                for k, v in {
                    "birthdate": args.birthdate,
                    "group": args.group,
                    "gpa": args.gpa,
                }.items()
                if v is not None
            }
            if not fields:
                raise ValueError("Не указано ни одного поля для обновления")
            updated = update_student(args.db, args.fio, **fields)
            if updated:
                print(f"Запись для '{args.fio}' успешно обновлена.")
            else:
                print(f"Студент '{args.fio}' не найден.")

    except (ValueError, KeyError) as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

```
# add
```
python -m src.lab09.cli_students add --fio "Смирнов Денис Петрович" --birthdate "2007-03-12" --group "БИВТ-26-6-1" --gpa 4.5 
```

![](../../images/lab09/add.png)
![](../../images/lab09/дп.png)

# list
![](../../images/lab09/list.png)
# find 
![](../../images/lab09/find.png)
# remove
![](../../images/lab09/remove.png)
![](../../images/lab09/без_дп.png)
# update
![](../../images/lab09/егоr.png)
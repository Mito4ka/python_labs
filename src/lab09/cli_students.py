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

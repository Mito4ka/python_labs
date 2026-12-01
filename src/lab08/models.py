from datetime import date

STUDENT_FIELDS = ("fio", "birthdate", "group", "gpa")


def make_student(fio: str, birthdate: str, group: str, gpa: float | int) -> dict:
    """Создать запись студента, проверив каждое поле."""
    if not isinstance(fio, str) or not fio.strip():
        raise ValueError("Поле 'fio' должно быть непустой строкой")

    if not isinstance(group, str) or not group.strip():
        raise ValueError("Поле 'group' должно быть непустой строкой")

    if not isinstance(birthdate, str):
        raise ValueError("Поле 'birthdate' должно быть строкой формата YYYY-MM-DD")

    try:
        b_date = date.fromisoformat(birthdate)
    except ValueError as err:
        raise ValueError(
            f"Поле 'birthdate' имеет неверный формат или несуществующую дату: {birthdate!r}"
        ) from err

    if b_date > date.today():
        raise ValueError(f"Поле 'birthdate' не может быть в будущем: {birthdate}")

    if isinstance(gpa, bool) or not isinstance(gpa, (int, float)):
        raise ValueError("Поле 'gpa' должно быть числом (int или float)")

    gpa_float = float(gpa)
    if not (0.0 <= gpa_float <= 5.0):
        raise ValueError(f"Поле 'gpa' должно быть в диапазоне от 0 до 5, получено: {gpa}")

    return {
        "fio": fio.strip(),
        "birthdate": birthdate,
        "group": group.strip(),
        "gpa": gpa_float,
    }


def validate_student (rec: dict) -> None:
    #  проверить набор ключей и каждое значение

    if not isinstance(rec, dict): 
        raise ValueError("rec не словарь")
    if set(rec.keys()) != set(STUDENT_FIELDS):
        raise ValueError("Неверный набор ключей в записи студента")
    #if "fio" not in rec: ^ выше стр уже включает
       # raise ValueError("no fio")
    make_student(rec["fio"], rec["birthdate"], rec["group"], rec["gpa"])


def student_age(rec: dict, today=None) -> int:
    validate_student(rec)
    b = date.fromisoformat(rec["birthdate"])
    today = today or date.today()
    age = today.year - b.year
    if (today.month, today.day) < (b.month, b.day):
        age -= 1
    return age




    #  проверить полноценность полей; вернуть копию, а не rec
def student_to_dict(rec: dict) -> dict:
    validate_student(rec)
    return {
        "fio": rec["fio"],
        "birthdate": rec["birthdate"],
        "group": rec["group"],
        "gpa": float(rec["gpa"]),
    }


def student_from_dict(d: dict) -> str:
    if not isinstance(d, dict):
        raise ValueError("Ожидался словарь для десериализации")

    if not set(STUDENT_FIELDS).issubset(d.keys()):
        raise ValueError("В словаре не хватает обязательных ключей")

    return make_student(d["fio"], d["birthdate"], d["group"], d["gpa"])


def format_student(rec: dict) -> str:
    validate_student(rec)

    parts = rec["fio"].split()
    if len(parts) >= 3:
        short_fio = f"{parts[0]} {parts[1][0]}.{parts[2][0]}."
    elif len(parts) == 2:
        short_fio = f"{parts[0]} {parts[1][0]}."
    else:
        short_fio = parts[0]


    age = student_age(rec)
    return f"{short_fio} ({rec['group']}), {age} лет, GPA {rec['gpa']:.2f}"

if __name__ == "__main__":
    s = make_student("Иванов Иван Иванович", "2007-05-14", "БИВТ-26-6-1", 4.3)
    print(format_student(s))

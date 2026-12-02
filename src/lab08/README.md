# Модель данных без классов: запись Student как словарь, валидация и сериализация
# Были реализованы два модуля с функциями, первый - для обработки и валидации записей, второй - для сериализации записей.
# Задание A: Реализовать модель Student (models.py)(обработка и валидация):
``` python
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

``` 
make_student - создание записи
validate_student - валидация готовой записи в виде словаря
student_age - вычисление возраста студента из записи
student_to_dict - создание копии записи
student_from_dict - десериалиазация из словаря
format_student - красивый вывод записи

# Задание B: Реализовать модуль serialize.py
tudents_from_json
проверяет, что json файл существует
открывает, сохраняет данные в data, проверяет, что данные есть, являются списком словарей
отдельно проверяет данные каждого студента:
если словарь битый, записывает в skipped номер студента (начиная с 1) и пояснение ошибки
если данные верны, выводит в терминал данные (формат функции format_student)
в терминал выводится сколько было пропущено и почему
``` python

def students_to_json(students: list[dict], path: str | Path) -> None:
 
    data = [student_to_dict(s) for s in students]
    final_path = Path(path)
    if final_path.suffix != '.json': 
        raise ValueError('Файл для результата должен быть в формате ".json"')
    final_path.parent.mkdir(parents=True, exist_ok=True)

    with open(final_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def students_from_json(path: str | Path) -> list[dict]:

    final_path = Path(path)
    if final_path.suffix != ".json":
        raise ValueError('Входной файл должен быть в формате ".json"')

    with open(final_path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    if not isinstance(raw_data, list):
        raise ValueError("Корневой элемент JSON должен быть списком (массивом)")

def students_from_json(path: str | Path) -> list[dict]:
    """Чтение и валидация списка студентов из .json файла (политика skip)."""
    final_path = Path(path)
    if final_path.suffix != ".json":
        raise ValueError('Входной файл должен быть в формате ".json"')

    with open(final_path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    if not isinstance(raw_data, list):
        raise ValueError("Корневой элемент JSON должен быть списком (массивом)")

    result = []
    errors = []
    for i, item in enumerate(raw_data, start=1):
        try:
            result.append(student_from_dict(item))
        except ValueError as e:
            errors.append(f"  №{i}: {e}")

    if errors:
        print(f"Пропущено записей: {len(errors)} из {len(raw_data)}")
        print("\n".join(errors))

    return result


```
Исходные данные в students_input:
``` python
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2007-05-14",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Анна Сергеевна",
    "birthdate": "2008-01-22",
    "group": "БИВТ-26-6-2",
    "gpa": 5
    
  },
  {
    "fio": "Сидоров Алексей Дмитриевич",
    "birthdate": "2006-11-03",
    "group": "БИВТ-26-6-1",
    "gpa": 3.75
  },

    {
    "fio": "Магда Яна Дмитриевна",
    "birthdate": "2009-12-03",
    "group": "БИВТ-26-6-4",
    "gpa": 4.9
      }
]
``` 
Исходные данные в students_bad (битые данные):

``` python
[
  {
    "fio": "Иванов Иван Иванович",
    "birthdate": "2003-02-30",
    "group": "БИВТ-26-6-1",
    "gpa": 4.3
  },
  {
    "fio": "Петрова Анна Сергеевна",
    "birthdate": "2008-01-22",
    "gpa": 5
    
  },
  {
    "fio": "Сидоров Алексей Дмитриевич",
    "birthdate": "2006-11-03",
    "group": "БИВТ-26-6-1",
    "gpa": 6.3

  },

    {
    "fio": "Магда Яна Дмитриевна",
    "birthdate": "2009-12-03",
    "group": "БИВТ-26-6-4",
    "gpa": 4.9
  }
]
``` 
Вывод в терменале:

![](../../images/lab08/a1.png)

Результат в students_output.json:

![](../../images/lab08/a2.png)

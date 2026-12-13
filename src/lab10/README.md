# ЛР10 — Структуры данных: Stack, Queue, Linked List и бенчмарки

# A. Реализовать стек и очередь
# стек
```
Стек работает по принципу Last In First Out (последний пришел - первый ушел). 
```

stack_is_empty — проверяет стек на пустоту (True / False). Сложность O(1): мгновенная проверка длины списка.

stack_push — добавляет элемент на вершину стека. Сложность O(1): вставка в конец списка выполняется за одно действие.

stack_pop — снимает и возвращает верхний элемент (при пустом стеке выбрасывает IndexError). Сложность O(1): удаляет последний элемент без сдвига остальных.

stack_peek — возвращает верхний элемент без удаления (или None, если стек пуст). Сложность O(1): прямое обращение к концу списка по индексу.

``` phyton
def stack_is_empty(st: list) -> bool:
    return not st


def stack_push(st: list, item: Any) -> None:
    st.append(item)


def stack_pop(st: list) -> Any:
        #  если stack_is_empty(st) -> выбросить IndexError с понятным текстом
    #  снять и вернуть верхний элемент
    if stack_is_empty(st) == True:
        raise IndexError("Невозможно извлечь элемент: стек пуст")
    return st.pop()



def stack_peek(st: list) -> Any | None:
    #  если стек пуст -> вернуть None, иначе последний элемент (st[-1])
    if stack_is_empty(st):
        return None 
    return st[-1]
```

# Очередь

```
Очередь (deque) работает по принципу First In First Out (первый пришел - первый ушел).
```
queue_is_empty — проверяет очередь на пустоту (True / False). Сложность O(1): мгновенная проверка наличия элементов.

queue_enqueue — добавляет элемент в конец очереди. Сложность O(1): вставка в конец двусторонней очереди выполняется за одно действие.

queue_dequeue — забирает и возвращает первый элемент из начала очереди (при пустой очереди выбрасывает IndexError). Сложность O(1): удаляет элемент слева без сдвига остальных.

queue_peek — возвращает первый элемент без удаления (или None, если очередь пуста). Сложность O(1): прямое обращение к началу очереди.

is_balanced — проверяет корректность расстановки скобок (), [], {}. Сложность O(n): один проход по строке, где каждая операция со стеком занимает O(1).

``` phyton 
def queue_is_empty(q: deque) -> bool:
    return not q


def queue_enqueue(q: deque, item: Any) -> None:
    # добавить элемент в конец очереди за O(1)
    q.append(item)


def queue_dequeue(q: deque) -> Any:
    if queue_is_empty(q):
         raise IndexError("Невозможно извлечь элемент: очередь пустая")
    # забрать и вернуть элемент с левого края -- popleft
    return q.popleft()


def queue_peek(q: deque) -> Any | None:
    # если очередь пуста 
    if queue_is_empty(q):
        return None 
    return q[0]
    


def is_balanced(s: str) -> bool:
    def is_balanced(s: str) -> bool:
    st = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in s:
        if ch in pairs.values():
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)
```
# Примеры выполнения функций

![](../../images/lab10/стек.png)

# B: односвязный список

# Linked list
```
Связный список - это цепочка узлов (Node), где каждый хранит значение (value) и ссылку на следующий (next).
```
ll_prepend — добавление элемента в начало списка и возврат новой головы.
Сложность O(1): создаёт один новый узел и сразу привязывает к нему текущую голову, не затрагивая остальные элементы.
ll_append — добавление элемента в конец списка с возвратом головы (для пустого списка новой головой становится созданный узел).
Сложность O(n): последовательно проходит по ссылкам от головы до самого последнего узла, чтобы присоединить новый элемент в хвост.
ll_from_list — сборка односвязного списка из обычного list (для пустого списка возвращает None).
Сложность O(n): проходит по элементам исходного списка с конца к началу и добавляет каждый в голову за O(1).
ll_to_list — преобразование связного списка обратно в обычный list.
Сложность O(n): один раз обходит все узлы от головы к хвосту и последовательно сохраняет их значения.
ll_length — подсчёт количества узлов в списке.
Сложность O(n): проходит по всей цепочке ссылок от головы до None, увеличивая счётчик на каждом шаге.
ll_insert — вставка элемента по заданному индексу idx с проверкой выхода за границы (IndexError).
Сложность O(1) в лучшем случае (вставка в самое начало при idx == 0) и O(n) в худшем, когда нужно отсчитать шаги до конца списка.
ll_remove — удаление первого узла со значением value (если элемент не найден или список пуст, выбрасывает ValueError).
Сложность O(1) в лучшем случае (если удаляется сама голова) и O(n) в худшем, когда приходится искать значение до конца списка.
ll_reverse — разворот односвязного списка на месте без выделения дополнительной памяти.
Сложность O(n): за один проход тремя указателями (prev, cur, nxt) меняет направление каждой ссылки на противоположное.
ll_repr — формирование наглядного строкового представления списка (например,  -> -> None, а для пустого списка — None).
Сложность O(n): последовательно обходит все узлы и склеивает их значения в единую строку.

``` phyton
class Node:
    def __init__(self, value: Any, next: "Node | None" = None):
        self.value = value
        self.next = next


def ll_prepend(head: Node | None, value: Any) -> Node:
    return Node(value, next=head)


def ll_append(head: Node | None, value: Any) -> Node:
    if head is None:
        return Node(value)

    current = head
    while current.next is not None:
        current = current.next
    current.next = Node(value)
    return head


def ll_length(head: Node | None) -> int:
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count


def ll_to_list(head: Node | None) -> list:
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def ll_from_list(values: list) -> Node | None:
    head = None
    for val in reversed(values):
        head = ll_prepend(head, val)
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    if idx < 0:
        raise IndexError("Index cannot be negative")
    if idx == 0:
        return ll_prepend(head, value)

    current = head
    for _ in range(idx - 1):
        if current is None:
            raise IndexError("Index out of range")
        current = current.next

    if current is None:
        raise IndexError("Index out of range")

    new_node = Node(value, next=current.next)
    current.next = new_node
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    if head is None:
        raise ValueError("Value not found in empty list")
    if head.value == value:
        return head.next

    current = head
    while current.next is not None:
        if current.next.value == value:
            current.next = current.next.next
            return head
        current = current.next

    raise ValueError(f"Value {value} not found in list")


def ll_reverse(head: Node | None) -> Node | None:
    prev = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def ll_repr(head: Node | None) -> str:
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    parts.append("None")
    return " -> ".join(parts)

```
# Примеры выполнения функций

![](../../images/lab10/В.png)

# C: бенчмарки
```
import timeit
from collections import deque
from src.lab04.io_txt_csv import write_csv
from src.lab10.linked_list import ll_prepend


def bench_queue(n: int) -> tuple[float, float]:
    """Измерение очереди: n раз list.pop(0) против n раз deque.popleft()."""
    lst = list(range(n))
    dq = deque(range(n))

    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_dq = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_dq


def bench_prepend(n: int) -> tuple[float, float]:
    """Измерение вставки в начало: n раз list.insert(0, 1) против n раз ll_prepend."""
    lst = []
    head = None

    t_list = timeit.timeit(lambda: lst.insert(0, 1), number=n)

    def run_ll():
        nonlocal head
        for x in range(n):
            head = ll_prepend(head, x)

    t_ll = timeit.timeit(run_ll, number=1)
    return t_list, t_ll


def main() -> None:
    rows = []
    header = ("операция", "n", "list", "deque/ll", "во сколько раз")

    for n in (10_000, 100_000):
        for op_name, bench_func in (("queue", bench_queue), ("prepend", bench_prepend)):
            t_list, t_fast = bench_func(n)
            ratio = t_list / t_fast if t_fast > 0 else 0.0
            rows.append((op_name, n, f"{t_list:.6f}", f"{t_fast:.6f}", f"{ratio:.2f}x"))

    print(f"{header[0]:<10} | {header[1]:<8} | {header[2]:<10} | {header[3]:<10} | {header[4]:<14}")
    print("-" * 64)
    for row in rows:
        print(f"{row[0]:<10} | {row[1]:<8} | {row[2]:<10} | {row[3]:<10} | {row[4]:<14}")

    out_path = "data/lab10/bench.csv"
    write_csv(rows, out_path, header)
    print(f"\nТаблица успешно сохранена в {out_path}")


if __name__ == "__main__":
    main()
```
# Результаты в терминале и в CSV

![](../../images/lab10/01.png)

![](../../images/lab10/02.png)

# Выводы

При увеличении размера данных в 10 раз (с 10 000 до 100 000):
• list.pop(0) медленнее deque.popleft(), и разрыв вырос почти в 11 раз (с 17.95x до 191.21x), потому что каждый вызов pop(0) сдвигает все оставшиеся элементы списка в памяти (итоговая сложность O(n²)), а popleft() работает за O(1).
• list.insert(0, x) медленнее ll_prepend, и разрыв вырос более чем в 9 раз (с 6.08x до 56.30x), потому что вставка в начало списка сдвигает весь массив вправо (O(n²)), а ll_prepend просто создаёт новый узел и меняет одну ссылку на голову (O(1)).
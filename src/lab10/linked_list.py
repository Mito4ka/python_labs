#Единственный класс в семестре — и у него только конструктор. Никаких других методов у Node быть не должно
from typing import Any


class Node:
    def __init__(self, value: Any, next: "Node | None" = None):
        self.value = value
        self.next = next


def ll_prepend(head: Node | None, value: Any) -> Node:
    # новый узел Node(value, next=head) и вернуть его
    return Node(value, next=head)


def ll_append(head: Node | None, value: Any) -> Node:
    if head is None:
        return Node(value)
    
    # иначе пройти бегунком current до последнего узла (current.next is None)
    current = head
    while current.next is not None:
        current = current.next
    # привязать current.next = Node(value) и вернуть исходный head
    current.next = Node(value)
    return head


def ll_length(head: Node | None) -> int:
    # пройти от head до None, считая количество узлов
    count = 0
    current = head
    while current is not None:
        count += 1
        current = current.next
    return count


def ll_to_list(head: Node | None) -> list:
    # пройти от head до None, собирая current.value в обычный list
    result = []
    current = head
    while current is not None:
        result.append(current.value)
        current = current.next
    return result


def ll_from_list(values: list) -> Node | None:
    # завести head = None
    head = None
    # пройти по reversed(values) и на каждом шаге обновлять head = ll_prepend(head, val)
    for val in reversed(values):
        head = ll_prepend(head, val)
    # вернуть head
    return head


def ll_insert(head: Node | None, idx: int, value: Any) -> Node:
    # если idx < 0 -> raise IndexError(...)
    if idx < 0:
        raise IndexError("Index cannot be negative")
    # если idx == 0 -> вернуть ll_prepend(head, value)
    if idx == 0:
        return ll_prepend(head, value)
    
    # пройти (idx - 1) шагов; если на каком-то шаге current is None -> raise IndexError(...)
    current = head
    for _ in range(idx - 1):
        if current is None:
            raise IndexError("Index out of range")
        current = current.next
    
    if current is None:
        raise IndexError("Index out of range")
        
    # вставить новый узел после current и вернуть head
    new_node = Node(value, next=current.next)
    current.next = new_node
    return head


def ll_remove(head: Node | None, value: Any) -> Node | None:
    # если head is None -> raise ValueError(...)
    if head is None:
        raise ValueError("Value not found in empty list")
    # если head.value == value -> вернуть head.next (удалили голову)
    if head.value == value:
        return head.next
    
    # идти бегунком current, пока current.next is not None:
    current = head
    while current.next is not None:
        # если current.next.value == value -> current.next = current.next.next и вернуть head
        if current.next.value == value:
            current.next = current.next.next
            return head
        current = current.next
    
    # если цикл дошёл до конца и ничего не нашли -> raise ValueError(...)
    raise ValueError(f"Value {value} not found in list")


def ll_reverse(head: Node | None) -> Node | None:
    # завести prev = None, cur = head
    prev = None
    cur = head
    # пока cur is not None:
    while cur is not None:
        # nxt = cur.next
        nxt = cur.next
        # cur.next = prev
        cur.next = prev
        # prev = cur
        prev = cur
        # cur = nxt
        cur = nxt
    # вернуть prev
    return prev


def ll_repr(head: Node | None) -> str:
    # собрать строки вида f"[{cur.value}]" в список parts
    parts = []
    cur = head
    while cur is not None:
        parts.append(f"[{cur.value}]")
        cur = cur.next
    # добавить в конец parts строку "None"
    parts.append("None")
    # склеить через " -> ".join(parts)
    return " -> ".join(parts)

def main() -> None:
    head = ll_from_list([1, 2, 3])
    print("Исходный список:", ll_repr(head))
    print("Длина списка:", ll_length(head))

    head = ll_prepend(head, 0)
    print("После ll_prepend(0):", ll_repr(head))

    head = ll_append(head, 4)
    print("После ll_append(4):", ll_repr(head))

    head = ll_insert(head, 2, 99)
    print("После ll_insert(2, 99):", ll_repr(head))

    head = ll_remove(head, 99)
    print("После ll_remove(99):", ll_repr(head))

    head = ll_reverse(head)
    print("После ll_reverse:", ll_repr(head))
    print("В обычный list:", ll_to_list(head))


if __name__ == "__main__":
    main()

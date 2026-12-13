from collections import deque
from typing import Any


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
    st = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in s:
        if ch in pairs.values():
            stack_push(st, ch)
        elif ch in pairs:
            if stack_is_empty(st) or stack_pop(st) != pairs[ch]:
                return False

    return stack_is_empty(st)

def main():
    st = []
    print(f"Стек: {st}, стек пуст? - {stack_is_empty(st)}")
    stack_push(st, 1)
    stack_push(st, 2)
    stack_push(st, 3)
    print(f"Стек после stack_push: {st}")
    print(f"Последний элемент стека: {stack_peek(st)}")
    stack_pop(st)
    print(f"Cтек после stack_pop: {st}")

    q = deque()
    print(f"Очередь пуста? - {queue_is_empty(q)}")
    queue_enqueue(q, 1)
    queue_enqueue(q, 2)
    queue_enqueue(q, 3)
    print(f"Очередь после queue_enqueue: ", list(q))
    print(f"Последний элемент очереди: {queue_peek(q)}")
    queue_dequeue(q)
    print(f"Очередь после queue_dequeue: ", list(q))

if __name__ == "__main__":
    main()
   

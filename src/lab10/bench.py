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
    


if __name__ == "__main__":
    main()

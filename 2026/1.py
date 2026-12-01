from utils import solve_problems
from math import prod
import heapq

def solve(data: list[str], most_frequent: bool):
    counts = {}
    for line in data:
        n = int(line)
        if n in counts:
            counts[n] = counts[n] + 1
        else:
            counts[n] = 1

    sign = 1 if most_frequent else -1

    heap = []
    for (n, count) in counts.items():
        el = (count * sign, n)
        if len(heap) >= 3:
            heapq.heappushpop(heap, el)
        else:
            heapq.heappush(heap, el)

    return prod(map(lambda i: i[1], heap))

def problem1(data: list[str]):
    return solve(data, most_frequent=True)

def problem2(data: list[str]):
    return solve(data, most_frequent=False)

solve_problems(1, [problem1, problem2])

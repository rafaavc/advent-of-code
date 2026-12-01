from utils import solve_problems
from math import prod
from collections import Counter
from heapq import nlargest, nsmallest

def solve(data: list[str], most_frequent: bool):
    counter = Counter(map(int, data))
    selection_fn = nlargest if most_frequent else nsmallest
    top3 = selection_fn(3, counter, lambda n: counter[n])
    return prod(top3)

def problem1(data: list[str]):
    return solve(data, most_frequent=True)

def problem2(data: list[str]):
    return solve(data, most_frequent=False)

solve_problems(1, [problem1, problem2])

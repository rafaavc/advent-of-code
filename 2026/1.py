from utils import solve_problems
from math import prod

def solve(data: list[str], most_frequent: bool):
    counts = {}
    for line in data:
        n = int(line)
        if n in counts:
            counts[n] = counts[n] + 1
        else:
            counts[n] = 1

    top3 = sorted(counts.items(), key = lambda item: item[1], reverse=most_frequent)[:3]
    return prod(top3)

def problem1(data: list[str]):
    return solve(data, most_frequent=True)

def problem2(data: list[str]):
    return solve(data, most_frequent=False)

solve_problems(1, [problem1, problem2])

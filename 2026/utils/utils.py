from typing import Callable, List, AnyStr, NewType
from os.path import exists
from time import time as get_time


def read_data(day: int, part: int, poc: bool):
    suffix = "-poc" if poc else ""
    file = f"./data/day{day}{suffix}"
    if not exists(file):
        file += f"-{part}"

    with open(file, "r") as f:
        return [line.rstrip("\n") for line in f.readlines()]

def solve_problems(day: int, solvers: List[Callable[[List[AnyStr]], int]], poc: bool = False):
    for (i, solver) in enumerate(solvers):
        problem_n = i + 1
        if solver is not None:
            print(f"Solving problem {problem_n}...")
            t = get_time()
            solution = solver(read_data(day, problem_n, poc))
            print(f"Problem {problem_n} solution ({round(get_time() - t, 2)}s) = {solution}")

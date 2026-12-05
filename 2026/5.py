from utils import solve_problems
from collections.abc import Callable

def get_op(op: str) -> Callable[[str], str]:
    match op:
        case "oct":
            return lambda current: format(int(current), 'o')
        case "bksp":
            return lambda current: "0" if len(current) == 1 else current[:-1]
        case s if "->" in s:
            [left, right] = s.split("->")
            return lambda current: current.replace(left, right)
        case s if s.startswith("*"):
            n = int(s[1:])
            return lambda current: str(int(current) * n)
        case s if s.startswith("/"):
            n = int(s[1:])
            return lambda current: str(int(current) //  n)
        case s:
            n = int(s)
            return lambda current: str(n) if current == "0" else current + str(n)

def problem1(data: list[str]):
    line = data[0]
    ops = [ get_op(op.strip("[]")) for op in line.split(" ") ]

    reachable = set("0")
    for _ in range(3):
        reachable = set(op(current) for op in ops for current in reachable)
    return sum(map(int, reachable))

def problem2(data: list[str]):
    line = data[0]
    ops = [ get_op(op.strip("[]")) for op in line.split(" ") ]

    reachable = set()
    candidates = ["0"]
    # iterative dfs
    while candidates:
        current = candidates.pop()
        for op in ops:
            next_candidate = op(current)
            if len(next_candidate) < 5 and next_candidate not in reachable:
                candidates.append(next_candidate)
                reachable.add(next_candidate)
        
    return sum(map(int, reachable))

solve_problems(5, [problem1, problem2])

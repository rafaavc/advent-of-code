from utils import solve_problems

def get_shortest_repeating_pattern(s: str) -> int:
    non_wildcard = [ (i, c) for i, c in enumerate(s) if c != '?' ]
    for n in range(1, len(s) + 1):
        section = [ '?' for _ in range(n) ]
        for i, c in non_wildcard:
            base = i % n
            if section[base] == '?':
                section[base] = c
            elif section[base] != c:
                break
        else:
            return n

    raise RuntimeError("This should be impossible")

def problem1(data: list[str]):
    return sum(get_shortest_repeating_pattern(line) for line in data)

def problem2(data: list[str]):
    return get_shortest_repeating_pattern("".join(data))

solve_problems(4, [problem1, problem2])

from utils import solve_problems

def problem1(data: list[str]):
    program = data[0]
    ordering = { c: i for i, c in enumerate("roygbv") }

    distance = 0
    position = 0
    for c in program:
        target = ordering[c]
        distance += (target - position) % 6 or 6
        position = target

    return distance

def problem2(data: list[str]):
    program = data[0]

    existing_colors = set(program)
    distance = 6 * len(program)

    # Taking into account the possibility of not all colors having representation.
    for i, c in enumerate("oygbv"):
        if c in existing_colors:
            return distance - (5 - i)

    return distance

solve_problems(2, [problem1, problem2])

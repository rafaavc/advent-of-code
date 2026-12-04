from utils import solve_problems

def problem1(data: list[str]):
    result = 0
    for line_idx in range(len(data)):
        line = data[line_idx]
        for i in range(len(line)):
            if line[i] == '.':
                continue
            for j in range(i + 1, len(line)):
                if line[j] == '.':
                    continue

                idx = line_idx + (j - i)
                if idx < len(data) and data[idx][i] == '#' and data[idx][j] == '#':
                    result += 1
                
    return result

# TODO: could just store a set of existing points and look at each combined pair.
def problem2(data: list[str]):
    def aux(base_y: int, base_x: int):
        def check_square(y_diff: int, x_diff: int) -> bool:
            def is_valid(y: int, x: int) -> bool:
                return y >= 0 and y < len(data) and x >= 0 and x < len(data[y])
            points = [
                (base_y + y_diff + x_diff, base_x + x_diff - y_diff),
                (base_y + x_diff, base_x - y_diff)
            ]
            return all(is_valid(y, x) and data[y][x] == '#' for y, x in points)

        intermediate_result = 0
        # only allowing a greater y prevents finding the same square more than once
        for y in range(base_y + 1, len(data)): 
            for x in range(base_x, len(data[y])):
                if data[y][x] == '#' and check_square(y - base_y, x - base_x):
                    intermediate_result += 1
        return intermediate_result

    result = 0
    for y in range(len(data)):
        for x in range(len(data[y])):
            if data[y][x] == '#':
                result += aux(y, x)
    return result
    

solve_problems(3, [problem1, problem2], poc = False)

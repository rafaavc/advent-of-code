from utils import solve_problems
from itertools import combinations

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


def problem2(data: list[str]):
    points = set((y, x) for y in range(len(data)) for x in range(len(data[y])) if data[y][x] == '#')

    def check_square(point1: tuple[int, int], point2: tuple[int, int]) -> bool:
        base_y, base_x = point1
        y_diff, x_diff = point2[0] - point1[0], point2[1] - point1[1]
        candidates = (
            (base_y + y_diff + x_diff, base_x + x_diff - y_diff),
            (base_y + x_diff, base_x - y_diff)
        )
        return all(point in points for point in candidates)

    result = 0
    for (point1, point2) in combinations(points, 2):
        # In order to guarantee that we only count each square once, we're looking
        # for the pair where the base point has the next point in its lower right quadrant.
        if point2[0] < point1[0]:
            point1, point2 = point2, point1

        if point2[0] > point1[0] and point2[1] >= point1[1]:
            result += 1 if check_square(point1, point2) else 0
        
    return result
    

solve_problems(3, [problem1, problem2])

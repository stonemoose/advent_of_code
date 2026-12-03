from aocd.models import Puzzle


def parse(input_data):
    return input_data.split()


def find_squares(x, y, trees):
    max_dist = min(len(trees) - x, len(trees[x]) - y)
    squares = 0
    for i in range(1, max_dist):
        squares += all(
            (
                trees[x + i][y] == "#",
                trees[x + i][y + i] == "#",
                trees[x][y + i] == "#",
            )
        )
    return squares


def find_rotated_squares(x, y, trees):
    squares = 0
    for x2 in range(1, min(len(trees) - x, len(trees[x]) - y)):
        for y2 in range(max(min(len(trees[x]) - x2 - y, x + 1), 1)):
            squares += all(
                (
                    trees[x + x2][y + y2] == "#",
                    trees[x + x2 - y2][y + y2 + x2] == "#",
                    trees[x - y2][y + x2] == "#",
                )
            )
    return squares


def solve(input_data):
    trees = parse(input_data)
    p1 = p2 = 0
    for x, line in enumerate(trees):
        for y, char in enumerate(line):
            if char == "#":
                p1 += find_squares(x, y, trees)
                p2 += find_rotated_squares(x, y, trees)
    return p1, p2


if __name__ == "__main__":
    puzzle = Puzzle(2026, 3)
    p1, p2 = solve(puzzle.input_data)
    if p1:
        puzzle.answer_a = p1
    if p2:
        puzzle.answer_b = p2

from collections import defaultdict

from aocd.models import Puzzle


def parse(input_data):
    return [int(line) for line in input_data.split()]


def solve(input_data):
    p1 = p2 = 0
    parsed = parse(input_data)
    counter = defaultdict(int)
    for id_num in parsed:
        counter[id_num] += 1
    sorted_ids = sorted(counter.items(), key=lambda x: x[1], reverse=True)
    p1 = sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]
    p2 = sorted_ids[-1][0] * sorted_ids[-2][0] * sorted_ids[-3][0]
    return p1, p2


if __name__ == "__main__":
    puzzle = Puzzle(2026, 1)
    p1, p2 = solve(puzzle.input_data)
    puzzle.answer_a = p1
    puzzle.answer_b = p2

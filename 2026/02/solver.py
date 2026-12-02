from collections import defaultdict

from aocd.models import Puzzle


def parse(input_data):
    return input_data.strip()


WAYPOINTS = "roygbv"


def solve(input_data):
    p1 = p2 = 0
    parsed = parse(input_data)
    for instruction in parsed:
        p1 += 1
        while WAYPOINTS[p1 % len(WAYPOINTS)] != instruction:
            p1 += 1

    rearranged_program = sorted(
        parsed,
        key=lambda x: (WAYPOINTS[1:] + WAYPOINTS[0]).find(x),
        reverse=True,
    )

    for instruction in rearranged_program:
        p2 += 1
        while WAYPOINTS[p2 % len(WAYPOINTS)] != instruction:
            p2 += 1
    return p1, p2


if __name__ == "__main__":
    puzzle = Puzzle(2026, 2)
    p1, p2 = solve(puzzle.input_data)

    puzzle.answer_a = p1
    puzzle.answer_b = p2

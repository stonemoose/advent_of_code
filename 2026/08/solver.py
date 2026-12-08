import math

from aocd.models import Puzzle


def parse(input_data):
    seed, start, length = input_data.splitlines()
    seed = seed.split(" ")[-1]
    start = int(start.split(" ")[-1]) - 1
    length = int(length.split(" ")[-1])
    return seed, start, length


def triangle_root(number):
    number = number + 1
    return math.ceil((math.sqrt(8 * number) - 1) / 2)


def triangle(n):
    return n * (n + 1) // 2


def triangle_diff(n):
    tri = triangle_root(n)
    return triangle(tri) - n - 1


def get_letter(i, seed):
    if i < len(seed):
        return seed[i]
    n = i - len(seed)
    return get_letter(triangle_diff(n) + triangle_root(n) - 1, seed)


def find_password(seed, start, length):
    return "".join([get_letter(i, seed) for i in range(start, start + length)])


def solve(input_data):
    seed, start, length = parse(input_data)
    p1 = find_password(seed, start, length)

    offset = 100_000_000_000_000
    p2 = find_password(seed, start + offset, length)
    return p1, p2


ex = """Seed: abcde
Password start: 60
Password length: 8"""

if __name__ == "__main__":
    puzzle = Puzzle(2026, 8)

    e1, e2 = solve(ex)
    assert e1 == "dceacbed"
    assert e2 == "edebcaac"
    p1, p2 = solve(puzzle.input_data)
    puzzle.answer_a = p1
    puzzle.answer_b = p2

from aocd.models import Puzzle


def parse(input_data):
    return input_data.split()


def shortest_sequence(barcode):
    for i in range(1, len(barcode)):
        instruction = list(barcode[:i])
        for n, letter in enumerate(barcode, i):
            if letter == "?":
                continue
            n_mod = n % len(instruction)
            if instruction[n_mod] == "?":
                instruction[n_mod] = letter
            elif instruction[n_mod] != letter:
                break
        else:
            return i
    return len(barcode)


def solve(input_data):
    parsed = parse(input_data)
    p1 = p2 = 0
    for line in parsed:
        p1 += shortest_sequence(line)
    p2 = shortest_sequence("".join(parsed))
    return p1, p2


if __name__ == "__main__":
    puzzle = Puzzle(2026, 4)
    p1, p2 = solve(puzzle.input_data)
    if p1:
        puzzle.answer_a = p1
    if p2:
        puzzle.answer_b = p2

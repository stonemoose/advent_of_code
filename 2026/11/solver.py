from aocd.models import Puzzle


def parse(input_data):
    return input_data.splitlines()


def run(program, initial):
    acc = initial
    for line in program:
        first, op, second, *extra = line.split()[2:]
        if extra:
            if extra[2] == ">" and acc <= int(extra[3]):
                continue
            if extra[2] == "<" and acc >= int(extra[3]):
                continue
        if op == "+":
            acc = eval(first) + eval(second)
        else:
            acc = eval(first) - eval(second)

    return acc


def opp_operator(first, op, second, acc_min, acc_max):
    if op == "+":
        if first == "acc":
            return acc_min - int(second), acc_max - int(second)
        else:
            return acc_min - int(first), acc_max - int(first)
    else:
        if first == "acc":
            return acc_min + int(second), acc_max + int(second)
        else:
            return int(first) - acc_max, int(first) - acc_min


def opposite_line(line, acc):
    first, op, second, *extra = line.split()[2:]
    if extra:
        if extra[2] == ">":
            if acc[0] <= int(extra[3]):
                yield (acc[0], min(acc[1], int(extra[3])))
            min_acc, max_acc = opp_operator(first, op, second, *acc)
            if max_acc > int(extra[3]):
                yield (max(min_acc, int(extra[3]) + 1), max_acc)
        if extra[2] == "<":
            if acc[1] >= int(extra[3]):
                yield (max(acc[0], int(extra[3])), acc[1])
            min_acc, max_acc = opp_operator(first, op, second, *acc)
            if min_acc < int(extra[3]):
                yield (min_acc, min(max_acc, int(extra[3]) - 1))
    else:
        yield opp_operator(first, op, second, *acc)


def compact(possible_accs):
    possible_accs.sort(key=lambda x: x[0])
    compacted = possible_accs[:1]
    for acc_min, acc_max in possible_accs[1:]:
        other_min, other_max = compacted[-1]
        if other_min <= acc_min <= (other_max + 1):
            compacted.pop()
            compacted.append((other_min, max(acc_max, other_max)))
        else:
            compacted.append((acc_min, acc_max))
    return compacted


def run_opposite(program, start):
    possible_accs = [(start, start)]
    for line in program[::-1]:
        next_it = []
        for acc in possible_accs:
            next_it += list(opposite_line(line, acc))
        possible_accs = compact(next_it)
    return possible_accs


def solve(input_data):
    parsed = parse(input_data)
    p1 = p2 = 0
    p1 = run(parsed, 2026)
    ranges = run_opposite(parsed, 2026)
    for min, max in ranges:
        p2 += max - min + 1
    return p1, p2


ex = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

if __name__ == "__main__":
    puzzle = Puzzle(2026, 11)
    e1, e2 = solve(ex)
    assert e1 == 3545
    assert e2 == 40
    p1, p2 = solve(puzzle.input_data)
    puzzle.answer_a = p1
    puzzle.answer_b = p2

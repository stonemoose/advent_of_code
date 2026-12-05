from aocd.models import Puzzle


def parse(input_data):
    return input_data.split()


def num_from_buttons(buttons):
    screen = 0
    for button in buttons:
        match tuple(button[1:-1]):
            case "*", num:
                screen = screen * int(num)
            case "/", num:
                screen = screen // int(num)
            case a, "-", ">", b:
                screen = int(str(screen).replace(a, b))
            case "o", "c", "t":
                screen = int(oct(screen)[2:])
            case "b", "k", "s", "p":
                if screen > 9:
                    screen = int(str(screen)[:-1])
                else:
                    screen = 0
            case [num]:
                if screen == 0:
                    screen = int(num)
                else:
                    screen = screen * 10 + int(num)
    return screen


def solve(input_data):
    parsed = parse(input_data)
    p1_nums = set()
    p2_nums = set()

    options = [[]]
    while options:
        presses = options.pop(0)
        num = num_from_buttons(presses)
        if len(str(num)) > 4:
            continue
        if num not in p2_nums:
            if len(presses) <= 3:
                p1_nums.add(num)
            p2_nums.add(num)
            for button in parsed:
                options.append(presses + [button])

    return sum(p1_nums), sum(p2_nums)


ex = "[9] [*9] [/2] [1->9] [oct] [bksp]"

if __name__ == "__main__":
    puzzle = Puzzle(2026, 5)
    e1, e2 = solve(ex)
    assert e1 == 4268
    assert e2 == 35332647
    p1, p2 = solve(puzzle.input_data)
    if p1:
        puzzle.answer_a = p1
    if p2:
        puzzle.answer_b = p2

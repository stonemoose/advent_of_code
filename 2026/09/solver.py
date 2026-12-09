from aocd.models import Puzzle


class Node:
    position: tuple[int, int]
    maybes: set[str, Node]
    maybe: set[str, Node]
    shape: str

    def __init__(self, position, shape):
        self.position = position
        self.shape = shape
        self.maybes = {dir: None for dir in "NESW"}
        self.locked = {dir: None for dir in "NESW"}

    def get_locked_dirs(self):
        return {dir for dir, node in self.locked.items() if node}

    def get_maybe_dirs(self):
        return {dir for dir, node in self.maybes.items() if node}

    def __hash__(self) -> int:
        return hash(self.shape)

    def add_maybe(self, other, direction):
        if other == "#":
            return
        self.maybes[direction] = other

    def change_maybe(self, old, new):
        for dir, node in self.maybes.items():
            if new == node and len(self.get_maybe_dirs()) > 2:
                self.maybes[dir] = None
            if old == node:
                self.maybes[dir] = new
                self.locked[dir] = new

    def set_shape(self, shape):

        if self.shape != ".":
            return False
        self.shape = shape

        match shape:
            case "7":
                self.maybes["S"].change_maybe(self, self.maybes["W"])
                self.maybes["W"].change_maybe(self, self.maybes["S"])
                for dir in "NE":
                    if self.maybes[dir]:
                        self.maybes[dir].change_maybe(self, None)
            case "F":
                self.maybes["S"].change_maybe(self, self.maybes["E"])
                self.maybes["E"].change_maybe(self, self.maybes["S"])
                for dir in "NW":
                    if self.maybes[dir]:
                        self.maybes[dir].change_maybe(self, None)
            case "J":
                self.maybes["N"].change_maybe(self, self.maybes["W"])
                self.maybes["W"].change_maybe(self, self.maybes["N"])
                for dir in "SE":
                    if self.maybes[dir]:
                        self.maybes[dir].change_maybe(self, None)
            case "L":
                self.maybes["N"].change_maybe(self, self.maybes["E"])
                self.maybes["E"].change_maybe(self, self.maybes["N"])
                for dir in "SW":
                    if self.maybes[dir]:
                        self.maybes[dir].change_maybe(self, None)
            case "-":
                self.maybes["W"].change_maybe(self, self.maybes["E"])
                self.maybes["E"].change_maybe(self, self.maybes["W"])
                for dir in "NS":
                    if self.maybes[dir]:
                        self.maybes[dir].change_maybe(self, None)
            case "|":
                self.maybes["N"].change_maybe(self, self.maybes["S"])
                self.maybes["S"].change_maybe(self, self.maybes["N"])
                for dir in "EW":
                    if self.maybes[dir]:
                        self.maybes[dir].change_maybe(self, None)
        return True

    def __eq__(self, other):
        if other is None:
            return False
        if type(other) == str:
            return self.shape == other
        if type(other) == Node:
            return self.position == other.position
        raise NotImplementedError

    def __str__(self):
        return self.shape


def parse(input_data):
    str_board = []
    if input_data.splitlines()[0].count("#") > 50:
        str_board = [list(line.strip()) for line in input_data.splitlines()]
    else:
        str_board = [list("#" + line + "#") for line in input_data.splitlines()]
        str_board.append(["#"] * len(str_board[0]))
        str_board.insert(0, ["#"] * len(str_board[0]))

    node_board: list[list[Node]] = []
    for y, line in enumerate(str_board):
        board_line = []
        for x, char in enumerate(line):
            if char == "#":
                board_line.append(Node((x, y), "#"))
            else:
                board_line.append(Node((x, y), "."))
        node_board.append(board_line)

    for y, line in enumerate(node_board):
        for x, node in enumerate(line):
            if node == "#":
                continue
            if node.shape in ".|LJ":
                node.add_maybe(node_board[y - 1][x], "N")
            if node.shape in ".|F7":
                node.add_maybe(node_board[y + 1][x], "S")
            if node.shape in ".|J7":
                node.add_maybe(node_board[y][x - 1], "W")
            if node.shape in ".|LF":
                node.add_maybe(node_board[y][x + 1], "E")

    for y, line in enumerate(str_board):
        for x, char in enumerate(line):
            if char != ".":
                node_board[y][x].set_shape(char)

    return str_board, node_board


SHAPES = {
    "|": set("NS"),
    "-": set("EW"),
    "F": set("SE"),
    "7": set("SW"),
    "L": set("NE"),
    "J": set("NW"),
}


def p1_iterate(board):
    max_x = len(board[0])
    max_y = len(board)
    change = True
    while change:
        change = False
        for y in range(max_y):
            for x in range(max_x):
                if board[y][x] != ".":
                    continue
                open = set()
                locked = set()
                if board[y - 1][x] in ".|F7":
                    open.add("N")
                    if board[y - 1][x] != ".":
                        locked.add("N")
                if board[y + 1][x] in ".|JL":
                    open.add("S")
                    if board[y + 1][x] != ".":
                        locked.add("S")
                if board[y][x - 1] in ".-FL":
                    open.add("W")
                    if board[y][x - 1] != ".":
                        locked.add("W")
                if board[y][x + 1] in ".-J7":
                    open.add("E")
                    if board[y][x + 1] != ".":
                        locked.add("E")

                if len(locked) == 2 or len(open) == 2:
                    for shape, key in SHAPES.items():
                        if key == locked or key == open:
                            board[y][x] = shape
                            change = True
    return board


def iterate(board: list[list[Node]]):
    change = True
    while change:
        change = False
        for line in board:
            for node in line:
                locked = node.get_locked_dirs()
                maybe = node.get_maybe_dirs()
                if len(locked) == 2 or len(maybe) == 2:
                    for shape, key in SHAPES.items():
                        if (key == locked or key == maybe) and node.set_shape(shape):
                            change = True
    return board


COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13, "#": 0, ".": 0}


def calculate_cost(board):
    cost = 0
    max_x = len(board[0])
    max_y = len(board)
    for y, line in enumerate(board[1:-1]):
        for x, char in enumerate(line[1:-1]):
            if type(char) == str:
                cost += COSTS[char] * (1 + y + x * 1000)
            else:
                cost += COSTS[char.shape] * (1 + y + x * 1000)
    return cost


def solve(input_data):
    p1 = p2 = 0
    str_board, node_board = parse(input_data)

    str_board = p1_iterate(str_board)
    p1 = calculate_cost(str_board)

    node_board = iterate(node_board)
    p2 = calculate_cost(node_board)

    return p1, p2


ex0 = """...#..
......
F...F.
L..7..
......
...#.."""

ex1 = """F-7
|#|
L-J"""

ex2 = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
.........."""

if __name__ == "__main__":
    puzzle = Puzzle(2026, 9)
    e0_1, e0_2 = solve(ex0)
    assert e0_1 == 290521
    assert e0_2 == 662985
    e1_1, e1_2 = solve(ex1)
    assert e1_1 == 50104
    e2_1, e2_2 = solve(ex2)
    assert e2_1 == 1853455
    assert e2_2 == 2663193

    p1, p2 = solve(puzzle.input_data)
    if p1:
        puzzle.answer_a = p1
    if p2:
        puzzle.answer_b = p2

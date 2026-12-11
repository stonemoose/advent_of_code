from collections import defaultdict
from copy import deepcopy

from aocd.models import Puzzle


class location:
    name: str
    computations: list
    location: int | None


def parse(input_data):
    calc_coords = defaultdict(list)
    instructions = input_data.splitlines()
    known_coords = {}
    for num, inst in enumerate(instructions):
        if "is at" in inst:
            loc, *_, coords = inst.split(" ")
            x, y = coords.split(",")
            known_coords[loc] = {"vars": {}, "const": (int(x), int(y)), "id": num}
        elif "between" in inst:
            loc, *_, first, _and, second = inst.split(" ")
            calc_coords[loc].append(
                {"vars": {first: 0.5, second: 0.5}, "const": (0, 0), "id": num}
            )
            calc_coords[first].append(
                {"vars": {loc: 2, second: -1}, "const": (0, 0), "id": num}
            )
            calc_coords[second].append(
                {"vars": {loc: 2, first: -1}, "const": (0, 0), "id": num}
            )
        else:
            loc, _is, coord, _from, other = inst.split(" ")
            xd, yd = coord.split(",")
            calc_coords[loc].append(
                {"vars": {other: 1}, "const": (int(xd), int(yd)), "id": num}
            )
            calc_coords[other].append(
                {"vars": {loc: 1}, "const": (-int(xd), -int(yd)), "id": num}
            )
    return known_coords, calc_coords


def pprint(str, path):
    return
    print(f"{'  ' * len(path)}{str}")


def get_coords(
    location, known_coords, calc_coords, used_rules=None, path=None, open=None
):
    if used_rules is None:
        used_rules = []
    if path is None:
        path = []
    if open is None:
        open = set()

    if location in known_coords:
        return known_coords[location]

    pprint(f"In {location=} {open=}", path)
    pprint(f"Possible: {calc_coords[location]}", path)
    for possible in calc_coords[location]:
        pprint(f"Checking {possible=}", path)
        if possible["id"] in used_rules:
            pprint("Rule already used", path)
            continue

        x, y = possible["const"]
        new_vars = {}
        for var, factor in possible["vars"].items():
            pprint(f"--Var+Const in {location=} {possible}", path)
            """Få tak i variabel!"""
            var_const = get_coords(
                var,
                known_coords,
                calc_coords,
                used_rules + [possible["id"]],
                path + [location],
                open | set(possible["vars"].keys()),
            )
            pprint(f"Got {var} = {var_const}", path)
            if var_const is None:
                continue

            possible["vars"][var] = 0
            delta_x, delta_y = var_const["const"]
            x += delta_x * factor
            y += delta_y * factor

            for other_var, other_factor in var_const["vars"].items():
                if other_var in possible["vars"]:
                    possible["vars"][other_var] += factor * other_factor
                else:
                    if other_var not in new_vars:
                        new_vars[other_var] = 0
                    new_vars[other_var] += factor * other_factor
        possible["vars"].update(new_vars)
        possible["const"] = (x, y)
        pprint(f"{location} found {possible=}", path)
        possible["vars"] = {
            key: value for key, value in possible["vars"].items() if value != 0
        }
        if location in possible["vars"]:
            loc_factor = 1 / possible["vars"][location]
            if loc_factor == 1:
                continue
            div_factor = loc_factor / (loc_factor - 1)
            del possible["vars"][location]
            for loc in possible["vars"]:
                possible["vars"][loc] *= div_factor
            possible["const"] = (
                possible["const"][0] * div_factor,
                possible["const"][1] * div_factor,
            )

        if not possible["vars"]:
            known_coords[location] = possible

        if all(var in open for var in possible["vars"]):
            pprint(
                f"{possible=} unsolved={[var for var in possible['vars'] if var not in path]}",
                path,
            )
            return possible


def solve(input_data):
    known_coords, calc_coords = parse(input_data)
    p1 = p2 = 0

    shovel = get_coords("SHOVEL", known_coords, calc_coords)["const"]
    p1 = f"{int(shovel[0])},{int(shovel[1])}"
    try:
        X = get_coords("X", known_coords, deepcopy(calc_coords))["const"]
    except:
        X = get_coords("X", known_coords, calc_coords)["const"]
    p2 = f"{int(X[0])},{int(X[1])}"
    return p1, p2


if __name__ == "__main__":
    puzzle = Puzzle(2026, 7)

    p1, p2 = solve(puzzle.input_data)
    puzzle.answer_a = p1
    puzzle.answer_b = p2

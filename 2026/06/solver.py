from collections import defaultdict
from functools import reduce

from aocd.models import Puzzle


def parse(input_data):
    parsed = defaultdict(list)
    for line in input_data.split():
        num, connected = line.split("-")
        for other_num in connected.split(","):
            parsed[int(num)].append(int(other_num))
            parsed[int(other_num)].append(int(num))
    return parsed


def bfs(start, connections):
    seen = {start}
    available = [(start, 0)]
    while available:
        current, dist = available.pop(0)
        for other in connections[current]:
            if other not in seen:
                seen.add(other)
                available.append((other, dist + 1))
    return dist


def get_distances(start, connections, goals):
    seen = {start}
    available = [(start, 0)]
    dist_to_goals = {}
    while available:
        current, dist = available.pop(0)
        if current in goals:
            dist_to_goals[current] = dist
        for other in connections[current]:
            if other not in seen:
                seen.add(other)
                available.append((other, dist + 1))
    return dist_to_goals


def coords_distance_away(start_coord, distance):
    possible_coords = set()
    x, y = start_coord
    for i in range(-distance, distance + 1):
        possible_coords.add((x + i, y + (distance - abs(i))))
        possible_coords.add((x + i, y - (distance - abs(i))))
    return possible_coords


def find_coordinates(start, connections, known_coords):
    dist_to_known = get_distances(start, connections, known_coords)

    possible_coords = {
        light: coords_distance_away(coord, dist_to_known[light])
        for light, coord in known_coords.items()
    }
    coord = reduce(set.intersection, possible_coords.values())
    if len(coord) == 1:
        return coord.pop()


def solve(input_data, goal=2026, known_coords=None):
    if known_coords is None:
        known_coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    connections = parse(input_data)
    distances = [(start, bfs(start, connections)) for start in connections]
    p1 = min(distances, key=(lambda x: x[1]))[0]

    for light in connections:
        coord = find_coordinates(light, connections, known_coords)
        if coord:
            known_coords[light] = coord
            goal_coord = find_coordinates(goal, connections, known_coords)
            if goal_coord:
                break
    p2 = f"{goal_coord[0]},{goal_coord[1]}"

    return p1, p2


if __name__ == "__main__":
    puzzle = Puzzle(2026, 6)

    p1, p2 = solve(puzzle.input_data)
    puzzle.answer_a = p1
    puzzle.answer_b = p2

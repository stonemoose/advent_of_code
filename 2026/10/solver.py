import heapq
from math import prod

from aocd.models import Puzzle

from aoc_functionality.grid_helper import DIRECTIONS_STRAIGHT


def parse(input_data):
    regions = []
    for region in input_data.split("\n\n"):
        regions.append(region.splitlines())
    return regions


cache = {}


def bfs(start, region):
    tuple_start = tuple(start)
    if tuple_start in cache:
        return cache[tuple_start]
    seen = set()
    available = [(start, 0)]
    while available:
        current, dist = available.pop(0)
        if current in seen:
            continue
        seen.add(current)
        x, y = current
        for dx, dy in DIRECTIONS_STRAIGHT:
            if region[x + dx][y + dy] == "S":
                cache[tuple_start] = dist + 1
                return dist + 1
            if region[x + dx][y + dy] in ".@":
                available.append(((x + dx, y + dy), dist + 1))


def min_instructions(region):
    instructions = 0
    global cache
    cache = {}
    for x, line in enumerate(region):
        for y, char in enumerate(line):
            if char == "@":
                instructions += bfs((x, y), region)
    return instructions


def heuristic(robots, region):
    return max(bfs(robot, region) for robot in robots)


def multi_bfs(starts, region):
    available = [(heuristic(starts, region), 0, starts)]
    seen = set()
    while available:
        _best, dist, robots = heapq.heappop(available)
        if tuple(robots) in seen:
            continue
        seen.add(tuple(robots))
        if all(region[x][y] == "S" for x, y in robots):
            return dist
        for dx, dy in DIRECTIONS_STRAIGHT:
            moved_robots = []
            for x, y in robots:
                if region[x + dx][y + dy] in ".@S":
                    moved_robots.append((x + dx, y + dy))
                else:
                    moved_robots.append((x, y))

            moved_best = heuristic(moved_robots, region) + dist + 1
            heapq.heappush(available, (moved_best, dist + 1, moved_robots))


def min_broadcast(region):
    robots = []
    global cache
    cache = {}
    for x, line in enumerate(region):
        for y, char in enumerate(line):
            if char == "@":
                robots.append((x, y))

    return multi_bfs(robots, region)


def solve(input_data):
    parsed = parse(input_data)
    p1 = p2 = 0
    p1 = prod(min_instructions(region) for region in parsed)
    p2 = prod(min_broadcast(region) for region in parsed)
    return p1, p2


ex = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""

if __name__ == "__main__":
    puzzle = Puzzle(2026, 10)
    e1, e2 = solve(ex)
    assert e1 == 48384
    assert e2 == 21 * 16 * 34
    p1, p2 = solve(puzzle.input_data)
    puzzle.answer_a = p1
    puzzle.answer_b = p2

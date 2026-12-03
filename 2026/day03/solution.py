"""Advent of Code minimal starter template.

Copy this file into a day folder (e.g. 2025/day01/solution.py), then fill in part1/part2.
Add helpers as you find yourself rewriting the same parsing code; see template.py for ideas.

    python solution.py              # checks EXAMPLES, then solves input.txt
    python solution.py sample.txt   # just solves a different file, no checks
"""
import bisect
import functools
import heapq
import itertools
import math
import re
import sys
from collections import Counter, defaultdict, deque
from pathlib import Path


def read_input(name="input.txt"):
    # Resolve relative to this script, so it works no matter which folder you run it from
    return (Path(__file__).parent / name).read_text().rstrip("\n")


def lines(text):
    """'a\\nb\\nc' -> ['a', 'b', 'c']"""
    return text.splitlines()


def ints(s):
    """Every integer in a string, including negatives: 'x=-3, y=14' -> [-3, 14]"""
    return [int(n) for n in re.findall(r"-?\d+", s)]


def parse(text):
    return lines(text)


def part1(data):
    result = 0
    grid = [[char for char in d] for d in data]
    num_rows, num_cols = len(grid), len(grid[0])

    for r in range(num_rows):
        for c in range(num_cols):
            if grid[r][c] == '#':
                side = 1

                while r + side in range(num_rows) and c + side in range(num_cols):
                    if (grid[r][c + side] == '#' and grid[r + side][c] == '#' and 
                        grid[r + side][c + side] == '#'):
                        result += 1
                    
                    side += 1

    return result


def part2(data):
    result = 0
    grid = [[char for char in d] for d in data]
    num_rows, num_cols = len(grid), len(grid[0])

    for r in range(num_rows):
        for c in range(num_cols):
            # Start with possible squares originating from (r, c) and try all rotations
            side = 1

            while r + side in range(num_rows) and c + side in range(num_cols):
                p1 = (r, c)  
                p2 = (r, c + side)
                p3 = (r + side, c)
                p4 = (r + side, c + side)

                for rotation in range(side):
                    if (grid[p1[0]][p1[1]] == '#' and grid[p2[0]][p2[1]] == '#'
                        and grid[p3[0]][p3[1]] == '#' and grid[p4[0]][p4[1]] == '#'):
                        result += 1
                    
                    p1 = (p1[0], p1[1] + 1)
                    p2 = (p2[0] + 1, p2[1])
                    p3 = (p3[0] - 1, p3[1])
                    p4 = (p4[0], p4[1] - 1)

                side += 1   
                
    return result


# Example inputs saved from the puzzle page, with the answers the puzzle gives for them.
# Leave an answer as None to skip checking that part (e.g. before part 2 is unlocked).
# If part 2 uses a different example, add it as another entry: "sample2.txt": (None, 42)
EXAMPLES = {
    "sample.txt": (None, 6),
}


def check_examples():
    for name, expected in EXAMPLES.items():
        if expected == (None, None):
            continue
        if not (Path(__file__).parent / name).exists():
            print(f"{name}: file not found, skipping")
            continue
        data = parse(read_input(name))
        for part, solve, want in [(1, part1, expected[0]), (2, part2, expected[1])]:
            if want is None:
                continue
            got = solve(data)
            status = "PASS" if str(got) == str(want) else f"FAIL (expected {want})"
            print(f"{name} part {part}: {got}  {status}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        data = parse(read_input(sys.argv[1]))
    else:
        check_examples()
        data = parse(read_input())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))

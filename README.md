# advent-of-code-solutions
My personal solutions to [Advent of Code](https://adventofcode.com/) puzzles, organized by year and day.

## Structure

```
<year>/
  dayXX/
    <solution>.py
```

Each script reads its puzzle input from `input.txt` in the current directory, so run it from inside its day folder:

```bash
cd 2023/day01
python calibration_sum.py
```

### Starting a new day

Copy [template.py](template.py) into the day's folder and fill in `part1` / `part2`. It reads `input.txt` next to the script (or a file you pass, e.g. `python solution.py sample.txt`) and includes helpers for common input shapes: lines, blank-line-separated blocks, integers, and character grids with neighbor lookups.

Prefer writing your own helpers? [template_minimal.py](template_minimal.py) has only the input reader plus `lines` and `ints`, so you can add helpers as you need them.

Both templates can check your code against the puzzle's example first: save the example input as `sample.txt` next to the script and put the expected answers in `EXAMPLES` (e.g. `"sample.txt": (3, 14)`). Running `python solution.py` then prints PASS/FAIL for each example before solving `input.txt`. Sample and input files are git-ignored.

## Years

### [2023](https://adventofcode.com/2023)

| Day | Puzzle | Solution |
| --- | --- | --- |
| 1 | [Trebuchet?!](https://adventofcode.com/2023/day/1) | [calibration_sum.py](2023/day01/calibration_sum.py) |
| 2 | [Cube Conundrum](https://adventofcode.com/2023/day/2) | [Part 1](2023/day02/cube_conumdrum_1.py), [Part 2](2023/day02/cube_conundrum_2.py) |
| 3 | [Gear Ratios](https://adventofcode.com/2023/day/3) | [gear_ratios.py](2023/day03/gear_ratios.py) |
| 4 | [Scratchcards](https://adventofcode.com/2023/day/4) | [scratchboards.py](2023/day04/scratchboards.py) |
| 6 | [Wait For It](https://adventofcode.com/2023/day/6) | [Part 1](2023/day06/wait_for_it.py), [Part 2](2023/day06/wait_for_it_2.py) |
| 8 | [Haunted Wasteland](https://adventofcode.com/2023/day/8) | [haunted_wasteland.py](2023/day08/haunted_wasteland.py) |
| 9 | [Mirage Maintenance](https://adventofcode.com/2023/day/9) | [mirage_maintenance.py](2023/day09/mirage_maintenance.py) |
| 12 | [Hot Springs](https://adventofcode.com/2023/day/12) | [hot_springs.py](2023/day12/hot_springs.py) |

### [2024](https://adventofcode.com/2024)

| Day | Puzzle | Solution |
| --- | --- | --- |
| 1 | [Historian Hysteria](https://adventofcode.com/2024/day/1) | |
| 2 | [Red-Nosed Reports](https://adventofcode.com/2024/day/2) | |
| 3 | [Mull It Over](https://adventofcode.com/2024/day/3) | |
| 4 | [Ceres Search](https://adventofcode.com/2024/day/4) | |
| 5 | [Print Queue](https://adventofcode.com/2024/day/5) | |
| 6 | [Guard Gallivant](https://adventofcode.com/2024/day/6) | |
| 7 | [Bridge Repair](https://adventofcode.com/2024/day/7) | |
| 8 | [Resonant Collinearity](https://adventofcode.com/2024/day/8) | |
| 9 | [Disk Fragmenter](https://adventofcode.com/2024/day/9) | |
| 10 | [Hoof It](https://adventofcode.com/2024/day/10) | |
| 11 | [Plutonian Pebbles](https://adventofcode.com/2024/day/11) | |
| 12 | [Garden Groups](https://adventofcode.com/2024/day/12) | |
| 13 | [Claw Contraption](https://adventofcode.com/2024/day/13) | |
| 14 | [Restroom Redoubt](https://adventofcode.com/2024/day/14) | |
| 15 | [Warehouse Woes](https://adventofcode.com/2024/day/15) | |
| 16 | [Reindeer Maze](https://adventofcode.com/2024/day/16) | |
| 17 | [Chronospatial Computer](https://adventofcode.com/2024/day/17) | |
| 18 | [RAM Run](https://adventofcode.com/2024/day/18) | |
| 19 | [Linen Layout](https://adventofcode.com/2024/day/19) | |
| 20 | [Race Condition](https://adventofcode.com/2024/day/20) | |
| 21 | [Keypad Conundrum](https://adventofcode.com/2024/day/21) | |
| 22 | [Monkey Market](https://adventofcode.com/2024/day/22) | |
| 23 | [LAN Party](https://adventofcode.com/2024/day/23) | |
| 24 | [Crossed Wires](https://adventofcode.com/2024/day/24) | |
| 25 | [Code Chronicle](https://adventofcode.com/2024/day/25) | |

### [2025](https://adventofcode.com/2025)

2025 has 12 puzzles instead of the usual 25.

| Day | Puzzle | Solution |
| --- | --- | --- |
| 1 | [Secret Entrance](https://adventofcode.com/2025/day/1) | [solution.py](2025/day01/solution.py) |
| 2 | [Gift Shop](https://adventofcode.com/2025/day/2) | [solution.py](2025/day02/solution.py) |
| 3 | [Lobby](https://adventofcode.com/2025/day/3) | [solution.py](2025/day03/solution.py) |
| 4 | [Printing Department](https://adventofcode.com/2025/day/4) | [solution.py](2025/day04/solution.py) |
| 5 | [Cafeteria](https://adventofcode.com/2025/day/5) | [solution.py](2025/day05/solution.py) |
| 6 | [Trash Compactor](https://adventofcode.com/2025/day/6) | |
| 7 | [Laboratories](https://adventofcode.com/2025/day/7) | |
| 8 | [Playground](https://adventofcode.com/2025/day/8) | |
| 9 | [Movie Theater](https://adventofcode.com/2025/day/9) | |
| 10 | [Factory](https://adventofcode.com/2025/day/10) | |
| 11 | [Reactor](https://adventofcode.com/2025/day/11) | |
| 12 | [Christmas Tree Farm](https://adventofcode.com/2025/day/12) | |

### [2026](https://adventofcode.com/2026)

Puzzles unlock daily starting December 1, 2026; titles will be added as they're released.

| Day | Puzzle | Solution |
| --- | --- | --- |
| 1 | [Dusty Shed](https://adventofcode.com/2026/day/1) | [solution.py](2026/day01/solution.py) |
| 2 | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | [solution.py](2026/day02/solution.py) |
| 3 | [Foggy Forest](https://adventofcode.com/2026/day/3) | [solution.py](2026/day03/solution.py) |
| 4 | [Day 4](https://adventofcode.com/2026/day/4) | |
| 5 | [Day 5](https://adventofcode.com/2026/day/5) | |
| 6 | [Day 6](https://adventofcode.com/2026/day/6) | |
| 7 | [Day 7](https://adventofcode.com/2026/day/7) | |
| 8 | [Day 8](https://adventofcode.com/2026/day/8) | |
| 9 | [Day 9](https://adventofcode.com/2026/day/9) | |
| 10 | [Day 10](https://adventofcode.com/2026/day/10) | |
| 11 | [Day 11](https://adventofcode.com/2026/day/11) | |
| 12 | [Day 12](https://adventofcode.com/2026/day/12) | |

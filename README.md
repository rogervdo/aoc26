# aoc26

Advent of Code 2026 solutions in Python.

```
main.py            # runner
days/2.py          # solution   -> part1(data), part2(data)
days/2.txt         # real input
days/2_test.txt    # example input for --test
```

## Usage

```sh
python main.py                    # run every day, both parts
python main.py --day 2            # one day
python main.py --day 2 --part 1   # one part
python main.py --day 2 --test     # use days/2_test.txt
python main.py --day 2,3 --part 2
```

Each day script exposes `part1(data)` and/or `part2(data)`, where `data` is
the contents of the matching `.txt` file. Return a value and the runner prints
it along with the elapsed time.

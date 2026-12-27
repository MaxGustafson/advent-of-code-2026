import argparse
from collections import deque
from itertools import product
from pathlib import Path


def process_command(
    command: str, value: int, dynamic_cache: dict[int, dict[str, int]]
) -> int:
    # Check the cache
    if value in dynamic_cache and command in dynamic_cache[value]:
        value = dynamic_cache[value][command]

    # Cache miss, calculate from scratch and save the calculation
    else:
        old_value: int = value

        if "*" in command:
            value *= int(command[1:])
        elif "/" in command:
            value = value // int(command[1:])
        elif "->" in command:
            old_digit, new_digit = command.split("->")
            value = int(str(value).replace(old_digit, new_digit))
        elif command == "oct":
            # format(..., 'o') gives '-10' for -8, unlike oct() which gives '-0o10'
            value = int(format(value, "o"))
        elif command == "bksp":
            remaining = str(value)[:-1]
            value = int(remaining) if remaining not in ("", "-") else 0
        elif str.isnumeric(command):
            value = int(command) if value == 0 else int(str(value) + command)
        else:
            raise RuntimeError("Unhandled Command")

        # Add value to cache
        if old_value not in dynamic_cache:
            dynamic_cache[old_value] = {}

        dynamic_cache[old_value][command] = value

    return value


def bfs_commands_iter(instruction_set: set[str], max_number: int) -> dict[int, tuple]:
    """BFS instructions to find all unique values which can be constructed from the instructions_set

    Use BFS to quickly prune dead branches. Only need to find one set of instructions for each value.
    Otherwise we could loop forever e.g. 0 --"5"--> 5 --"bksp"--> 0 --"5"--> 5 ..."""
    # Collect unique values - init for path "do nothing"
    unique_values: dict[int, tuple] = {0: ("",)}

    # Build a cache at distance x to get a nested dict of operations and what it returns for easy lookup instead of calc
    dynamic_cache: dict[int, dict[str, int]] = {}

    queue: deque[int] = deque([0])

    while queue:
        node_value = queue.popleft()
        for command in instruction_set:
            value = process_command(command, node_value, dynamic_cache)
            if value > max_number or value in unique_values:
                continue
            unique_values[value] = (*unique_values[node_value], command)
            queue.append(value)

    return unique_values


def get_values_from_combinations(combinations: list[tuple]):
    unique_values: dict[int, tuple] = {}

    # Build a cache at distance x get a nested dict of operation and what it returns for easy lookup instead of calc
    dynamic_cache: dict[int, dict[str, int]] = {}
    for c in combinations:
        value: int = 0
        for command in c:
            value = process_command(command, value, dynamic_cache)

        if value not in unique_values:
            unique_values[value] = c

    return unique_values


def build_combinations(
    instructions: list[str], max_nbr_combinations: int
) -> list[tuple]:
    c: list[tuple] = []

    for i in range(max_nbr_combinations):
        c = c + [a for a in product(instructions, repeat=i + 1)]

    # Validate input
    elem_1 = instructions[0]
    elem_2 = instructions[1]
    elem_3 = instructions[-1]
    assert (elem_1,) in c
    assert (elem_1, elem_2) in c
    assert (elem_2, elem_1) in c
    assert (elem_1, elem_2, elem_3) in c
    assert (elem_2, elem_1, elem_3) in c
    assert (elem_3, elem_2, elem_1) in c
    assert (elem_1, elem_1) in c
    assert c.count((elem_1,)) == 1

    return c


def read_input(path: Path) -> list[str]:
    with open(path, "r") as file:
        return file.read().strip().replace("[", "").replace("]", "").split(" ")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AoC 2026 day 5")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "data/input_mini.txt",
        help="puzzle input file (default: data/input_mini.txt)",
    )
    parser.add_argument("-d", "--debug", action="store_true", help="Run with debugging")
    parser.add_argument(
        "-pt", "--parttwo", action="store_true", help="Run part 2 of the solution"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    instructions: list[str] = read_input(args.input)

    if not args.parttwo:
        # if args.parttwo:
        _MAX_NUMBER_COMBINATIONS: int = 3
        combinations: list[tuple] = build_combinations(
            instructions, _MAX_NUMBER_COMBINATIONS
        )

        unique_values = get_values_from_combinations(combinations)
    else:
        instruction_set: set[str] = {i for i in instructions}
        max_number = 9999
        unique_values = bfs_commands_iter(instruction_set, max_number)

    print(sum([k for k in unique_values]))


if __name__ == "__main__":
    main()

import argparse
from itertools import product
from pathlib import Path


def get_values_from_combinations(combinations: list[tuple]):
    unique_values: dict[int, tuple] = dict()
    for c in combinations:
        value: int = 0

        print(c)
        for command in c:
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

        if value not in unique_values:
            unique_values[value] = c

    print(unique_values)
    print(sum([k for k in unique_values]))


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
        return file.read().replace("[", "").replace("]", "").split(" ")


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
    _MAX_NUMBER_COMBINATIONS: int = 3
    args = parse_args()
    instructions: list[str] = read_input(args.input)

    combinations: list[tuple] = build_combinations(
        instructions, _MAX_NUMBER_COMBINATIONS
    )

    get_values_from_combinations(combinations)


if __name__ == "__main__":
    main()

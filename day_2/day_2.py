from pathlib import Path
import argparse


def build_lookup_table(sequence: str) -> dict[str, int]:
    # Repeat the sequence to ensure we find all distances
    repeated_sequence: str = sequence + sequence
    # Find the unique values in the sequence
    unique_sequence: set = {x for x in sequence}

    travel_cost_dict: dict[str, int] = {}

    for from_colour in unique_sequence:
        for to_colour in unique_sequence:
            str_key: str = from_colour + to_colour

            from_index = repeated_sequence.find(from_colour)
            to_index = repeated_sequence.find(to_colour, from_index + 1)

            travel_cost_dict[str_key] = to_index - from_index

    return travel_cost_dict


def find_total_travel_cost(
    initial_colour: str, travel_steps: list[str], travel_costs: dict[str, int]
) -> int:
    total_cost: int = 0
    current_colour: str = initial_colour

    for next_colour in travel_steps:
        total_cost += travel_costs[current_colour + next_colour]
        current_colour = next_colour

    print(total_cost)


def read_input(path: Path) -> list[str]:
    with open(path, "r") as file:
        return [x for x in file.read()]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AoC 2026 day 2")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "data/input_mini.txt",
        help="puzzle input file (default: data/input_mini.txt)",
    )
    return parser.parse_args()


def main() -> None:
    _SEQUENCE: str = "roygbv"
    start_colour: str = _SEQUENCE[0]

    args = parse_args()
    travel_cost_dict: dict[str, int] = build_lookup_table(_SEQUENCE)
    travel_steps: list[int] = read_input(args.input)
    find_total_travel_cost(start_colour, travel_steps, travel_cost_dict)


if __name__ == "__main__":
    main()

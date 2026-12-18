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
    sequence: str, travel_steps: list[str], travel_costs: dict[str, int]
) -> None:
    total_cost: int = 0
    current_colour: str = sequence[0]

    for next_colour in travel_steps:
        total_cost += travel_costs[current_colour + next_colour]
        current_colour = next_colour

    print(total_cost)


def find_rearranged_cost(
    sequence: str, travel_steps: list[str], travel_costs: dict[str, int]
) -> None:
    # Keep a dict of all remaining steps which can be taken from a colour
    # During iterating when no more steps are available, remove it from here
    available_steps: dict[str, dict[str, int]] = {
        from_colour: {
            to_colour: travel_costs[from_colour + to_colour] for to_colour in sequence
        }
        for from_colour in sequence
    }

    total_cost: int = 0
    current_colour: str = sequence[0]

    # Iterate steps untill there are none left.
    # Always take longest step if available
    # If it's not available, remove from availablility
    while travel_steps:
        # Get the longest available step
        step_choices: dict[str, int] = available_steps[current_colour]
        longest_available_colour: str = max(step_choices, key=step_choices.get)

        # If a colour is no longer an option, pop from all availible steps so it is no longer selected
        if longest_available_colour not in travel_steps:
            for v in available_steps.values():
                v.pop(longest_available_colour)
        else:
            idx: int = travel_steps.index(longest_available_colour)
            total_cost += travel_costs[current_colour + longest_available_colour]
            current_colour = longest_available_colour
            travel_steps.pop(idx)

    print(total_cost)


def read_input(path: Path) -> list[str]:
    with open(path, "r") as file:
        return [x for x in file.read().strip()]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AoC 2026 day 2")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "data/input_mini.txt",
        help="puzzle input file (default: data/input_mini.txt)",
    )
    parser.add_argument(
        "-pt", "--parttwo", action="store_true", help="Run part 2 of the solution"
    )
    return parser.parse_args()


def main() -> None:
    _SEQUENCE: str = "roygbv"

    args = parse_args()
    travel_cost_dict: dict[str, int] = build_lookup_table(_SEQUENCE)
    travel_steps: list[int] = read_input(args.input)

    if not args.parttwo:
        find_total_travel_cost(_SEQUENCE, travel_steps, travel_cost_dict)
    else:
        find_rearranged_cost(_SEQUENCE, travel_steps, travel_cost_dict)


if __name__ == "__main__":
    main()

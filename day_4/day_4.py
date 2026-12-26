import argparse
from itertools import batched
from pathlib import Path


def _compare_chunks_with_wildcards(target_pattern: str, candidate_pattern: str):
    # Find wildcards ? in each string and replace them with the char in the other string to force a match

    new_target_pattern: str = ""
    for i in range(len(target_pattern)):
        if (
            target_pattern[i] == "?"
            and i < len(candidate_pattern)
            and candidate_pattern[i] == "?"
        ):
            new_target_pattern += "?"  # Keep the wildcard

        elif (
            target_pattern[i] == "?"
            and i < len(candidate_pattern)
            and candidate_pattern[i] != "?"
        ):
            new_target_pattern += candidate_pattern[i]
        else:
            new_target_pattern += target_pattern[i]

    print(f"target: {target_pattern} -> {new_target_pattern}")

    new_candidate_pattern: str = ""
    for i in range(len(candidate_pattern)):
        if candidate_pattern[i] == "?" and target_pattern[i] == "?":
            new_candidate_pattern += "?"  # Keep the wildcard

        elif candidate_pattern[i] == "?" and target_pattern[i] != "?":
            new_candidate_pattern += target_pattern[i]
        else:
            new_candidate_pattern += candidate_pattern[i]

    return (
        new_target_pattern.startswith(new_candidate_pattern),
        new_target_pattern,
        new_candidate_pattern,
    )


def _iterate_chunks(chunks: list[str]):
    target_pattern: str = chunks.pop(0)

    if not chunks:
        raise ValueError("Empty Input")

    new_target_pattern = target_pattern  # Default assign
    # Compare every subsequent pattern to target_pattern
    for c in chunks:
        is_repeatable, new_target_pattern, _ = _compare_chunks_with_wildcards(
            target_pattern, c
        )

        if not is_repeatable:
            print(f"No match for {target_pattern}")
            return None

        target_pattern = new_target_pattern

    print(f"Found repeatable pattern(s) : {new_target_pattern}")
    return new_target_pattern


def minimze_instructions(barcode: str) -> int:
    print(f"barcode = {barcode}")
    l: int = len(barcode)
    bc = [b for b in barcode]  # array representation of barcode

    for chunk_size in range(1, l, 1):
        chunks = [
            "".join(b) for b in batched(bc, chunk_size)
        ]  # Represent as string to make substring matching work

        repeatable_pattern: str | None = _iterate_chunks(chunks)

        # If there is a repatable pattern, return the length and break. No need to find a longer
        if repeatable_pattern:
            return len(repeatable_pattern)

    return l  # fallback


def process_barcodes(barcodes: list[str]):
    ttl_cost: int = 0
    for b in barcodes:
        ttl_cost += minimze_instructions(b)

    return ttl_cost


def read_input(path: Path) -> list[str]:
    with open(path, "r") as file:
        return [line.strip() for line in file]


def read_input_2(path: Path) -> list[str]:
    with open(path, "r") as file:
        return [file.read().replace("\n", "")]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AoC 2026 day 4")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "data/input_mini_2.txt",
        help="puzzle input file (default: data/input_mini.txt)",
    )
    parser.add_argument("-d", "--debug", action="store_true", help="Run with debugging")
    parser.add_argument(
        "-pt", "--parttwo", action="store_true", help="Run part 2 of the solution"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.parttwo:
        input: list[str] = read_input_2(args.input)
    else:
        input: list[str] = read_input(args.input)
    ttl_cost: int = process_barcodes(input)

    print(f"Part 1 - Total Cost : {ttl_cost}")


if __name__ == "__main__":
    main()

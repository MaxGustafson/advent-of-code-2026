import argparse
from itertools import batched, product
from pathlib import Path


# TODO: This is too slow. Cannot brute force every combination
def _get_all_possible_barcodes(barcode: str, wildcard_set: set[str]) -> set[str]:
    barcode_combinations: set[str] = set()

    # Find indexes of "?"
    wild_card_indexes = [idx for idx, ch in enumerate(barcode) if ch == "?"]

    # product (set, len = n) -> len(set) ** n iterations
    # print(f"{len(wildcard_set)} ** {len(wild_card_indexes)} = {len(wildcard_set) ** len(wild_card_indexes)} iterations")
    for wildcard_char_fillers in product(
        sorted(wildcard_set), repeat=len(wild_card_indexes)
    ):
        chars = list(barcode)  # list representation
        # Replace each "?" with a wildcard
        for idx, ch in zip(wild_card_indexes, wildcard_char_fillers):
            chars[idx] = ch

        barcode_combinations.add("".join(chars))

    return barcode_combinations


def _iterate_chunks(chunks: list[str], wildcard_set: set[str]):
    target_pattern: str = chunks.pop(0)
    print(f"target_pattern = {target_pattern}")
    print(f"chunks = {chunks}")

    if "?" in target_pattern:
        target_pattern_combinations: set[str] = _get_all_possible_barcodes(
            target_pattern, wildcard_set
        )
    else:
        target_pattern_combinations = {target_pattern}
    # Compare every subsequent pattern to target_pattern
    for c in chunks:
        if "?" in c:
            c_combinations: set[str] = _get_all_possible_barcodes(c, wildcard_set)
        else:
            c_combinations = {c}

        # Overrite possible target combinations with feasible ones
        target_pattern_combinations: set[str] = {
            a
            for a in target_pattern_combinations
            for b in c_combinations
            if a.startswith(b)
        }

        if not target_pattern_combinations:
            print(f"No match for {target_pattern}")
            return set()  # Return empty set if no possible repeatable patterns

    # If all chunks pass, we have found a repeatiable pattern
    print(f"Found repeatable pattern(s) : {target_pattern_combinations}")
    return target_pattern_combinations


def minimze_instructions(barcode: str) -> int:
    print(f"barcode = {barcode}")
    l: int = len(barcode)
    bc = [b for b in barcode]  # array representation of barcode

    # Build set of possible wildcard chars to replace ? with
    wildcard_set: set[str] = set(barcode)
    wildcard_set.discard("?")

    if not wildcard_set:
        wildcard_set = {"m"}  # placeholder for full ? string

    for chunk_size in range(1, l + 1, 1):
        chunks = [
            "".join(b) for b in batched(bc, chunk_size)
        ]  # Represent as string to make substring matching work

        repeatable_pattern: set[str] = _iterate_chunks(chunks, wildcard_set)

        # If there is a repatable pattern, return the length and break. No need to find a longer
        if repeatable_pattern:
            pattern: str = next(iter(repeatable_pattern))
            print(f"Found final repeatable pattern = {pattern}")
            return len(pattern)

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

    if args.parttwo:
        input: list[str] = read_input_2(args.input)
    else:
        input: list[str] = read_input(args.input)
    ttl_cost: int = process_barcodes(input)

    print(f"Part 1 - Total Cost : {ttl_cost}")


if __name__ == "__main__":
    main()

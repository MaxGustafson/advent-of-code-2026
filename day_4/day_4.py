import argparse
from itertools import batched, product
from pathlib import Path


def _get_all_possible_barcodes(barcode: str) -> set[str]:
    barcode_combinations: set[str] = set()
    wildcard_set: set[str] = set(barcode)
    wildcard_set.discard("?")

    if not wildcard_set:
        wildcard_set = {"m"}  # placeholder for full ? string

    # Find indexes of "?"
    wild_card_indexes = [idx for idx, ch in enumerate(barcode) if ch == "?"]

    for wildcard_char_fillers in product(
        sorted(wildcard_set), repeat=len(wild_card_indexes)
    ):
        chars = list(barcode)  # list representation
        # Replace each "?" with a wildcard
        for idx, ch in zip(wild_card_indexes, wildcard_char_fillers):
            chars[idx] = ch

        barcode_combinations.add("".join(chars))

    return barcode_combinations


def minimze_instructions(barcode: str) -> int:
    print(barcode)
    l: int = len(barcode)

    # Find all possible combinations of barcodes
    barcode_combinations: set[str] = _get_all_possible_barcodes(barcode)

    for chunk_size in range(1, l + 1, 1):
        for bc in barcode_combinations:
            chunks = [
                "".join(b) for b in batched(bc, chunk_size)
            ]  # Represent as string to make substring matching work
            target_pattern: str = chunks.pop(0)

            # Compare every subsequent pattern to target_pattern
            repteable_pattern: bool = True
            for c in chunks:
                if not target_pattern.startswith(c):
                    repteable_pattern = False
                    break

            if repteable_pattern:
                print(
                    f'Minimum instruction size: {chunk_size} found for combination "{bc}"'
                )
                return chunk_size

    return l  # fallback


def process_barcodes(barcodes: list[str]):
    ttl_cost: int = 0
    for b in barcodes:
        ttl_cost += minimze_instructions(b)

    return ttl_cost


def read_input(path: Path) -> list[str]:
    with open(path, "r") as file:
        return [line.strip() for line in file]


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
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input: list[str] = read_input(args.input)
    ttl_cost: int = process_barcodes(input)

    print(f"Part 1 - Total Cost : {ttl_cost}")


if __name__ == "__main__":
    main()

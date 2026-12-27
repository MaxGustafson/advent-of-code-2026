import argparse
from itertools import batched
from pathlib import Path


def _merge_chunks(pattern: str, chunk: str) -> str:
    """Merge chunk into pattern, filling wildcards. None if they conflict.

    Ex:
    pattern = "a?a", chunk = "aba" -> "aba"
    pattern = "??a", chunk = "b??" -> "b?a"
    pattern = "a?a", chunk = "ab" -> "aba"
    patten = "a?a", chunk = "b" -> "" #No repeatable pattern
    """

    if any(p != c and "?" not in (p, c) for p, c in zip(pattern, chunk)):
        return ""
    merged = "".join(c if p == "?" else p for p, c in zip(pattern, chunk))
    return merged + pattern[len(chunk) :]  # last chunk may be shorter


def _find_repeatable_pattern(chunks: list[str], _debug: bool):
    target_pattern, *remaining_chunks = chunks

    _debug_init_target_pattern: str = target_pattern  # Default assign
    # Compare every subsequent pattern to target_pattern
    for c in remaining_chunks:
        target_pattern = _merge_chunks(target_pattern, c)

        if not target_pattern:
            if _debug:
                print(f"No match for {_debug_init_target_pattern}")
            return None

    if _debug:
        print(f"Found repeatable pattern : {target_pattern}")
    return target_pattern


def minimze_instructions(barcode: str, _debug) -> int:
    print(f"barcode = {barcode}")
    l: int = len(barcode)
    bc = [b for b in barcode]  # array representation of barcode

    for chunk_size in range(1, l, 1):
        chunks = [
            "".join(b) for b in batched(bc, chunk_size)
        ]  # Represent as string to make substring matching work

        repeatable_pattern: str | None = _find_repeatable_pattern(chunks, _debug)

        # If there is a repatable pattern, return the length and break. No need to find a longer one
        if repeatable_pattern:
            return chunk_size

    return l  # fallback - pattern is the entire barcode


def process_barcodes(barcodes: list[str], _debug: bool):
    ttl_cost: int = 0
    for b in barcodes:
        ttl_cost += minimze_instructions(b, _debug)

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
    ttl_cost: int = process_barcodes(input, args.debug)

    print(f"Total Cost : {ttl_cost}")


if __name__ == "__main__":
    main()

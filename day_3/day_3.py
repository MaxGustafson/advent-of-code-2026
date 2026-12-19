import argparse
from pathlib import Path
from typing import Literal

# Coordinates
Coord = tuple[int, int]


def _add_neighbour_tree(
    idx_tree_1: Coord,
    idx_tree_2: Coord,
    tree_coordinates: dict[Coord, dict[int, set[Coord]]],
    direction: Literal["vertical", "horizontal", "diagonal"],
    debug: bool,
) -> None:
    if (
        direction == "vertical" or direction == "diagonal"
    ):  # diagonal is same distance independant of direction
        distance: int = abs(idx_tree_1[0] - idx_tree_2[0])
    elif direction == "horizontal":
        distance: int = abs(idx_tree_1[1] - idx_tree_2[1])

    if distance <= 0:
        raise ValueError(
            f"Computed negative or 0 distance between neigbours {distance}"
        )

    # Initialize set if it does not exist
    if distance not in tree_coordinates[idx_tree_1]:
        tree_coordinates[idx_tree_1][distance] = set()

    # Add the neighbour
    if debug:
        print(
            f"{idx_tree_1} and {idx_tree_2} are now neighbours of distance {distance}"
        )
    tree_coordinates[idx_tree_1][distance].add(idx_tree_2)

    # Only do neighbouring one way to avoide later deduplication. Top left corner owns the square
    # tree_coordinates[idx_tree_2][distance].add(idx_tree_1)


def _add_tree(
    idx: Coord,
    tree_coordinates: dict[Coord, dict[int, set[Coord]]],
    debug: bool,
) -> None:
    if idx not in tree_coordinates:
        tree_coordinates[idx] = {}
        if debug:
            print(f"Added new tree at {idx} : {tree_coordinates}")


def _walk(
    input_chart: list[str], r: int, c: int, dr: Literal[-1, 0, 1], dc: Literal[-1, 0, 1]
):
    while 0 <= r < len(input_chart) and 0 <= c < len(input_chart[r]):
        yield input_chart[r][c], (r, c)
        r += dr
        c += dc


def _find_tree_neighbours(
    start_coordinates: Coord,
    input_chart: list[str],
    tree_coordinates: dict[Coord, dict[int, set[Coord]]],
    debug: bool,
):
    # Find horizontal neighbour
    for val, coord in _walk(
        input_chart, start_coordinates[0], start_coordinates[1] + 1, 0, 1
    ):
        if val == "#":
            # Add the new tree to coordinates
            _add_tree(coord, tree_coordinates, debug)
            _add_neighbour_tree(
                start_coordinates, coord, tree_coordinates, "horizontal", debug
            )

    # Find vertical neighbour
    for val, coord in _walk(
        input_chart, start_coordinates[0] + 1, start_coordinates[1], 1, 0
    ):
        if val == "#":
            # Add the new tree to coordinates
            _add_tree(coord, tree_coordinates, debug)
            _add_neighbour_tree(
                start_coordinates, coord, tree_coordinates, "vertical", debug
            )

    # Find diagonal neighbour
    for val, coord in _walk(
        input_chart, start_coordinates[0] + 1, start_coordinates[1] + 1, 1, 1
    ):
        if val == "#":
            # Add the new tree to coordinates
            _add_tree(coord, tree_coordinates, debug)
            _add_neighbour_tree(
                start_coordinates, coord, tree_coordinates, "diagonal", debug
            )


def find_squares(input_chart: list[str], debug: bool):
    # Key = coordinate of a tree (row,col)
    # Value = dict representing distance from tree, and the coordinate of the neighbour at that distance
    # A tree with coordinate (0,0) with a neighbour at (0,1), one at (1,0) and one at (2,0) will be represented by

    # {
    #         (0,0) : {
    #               1 : {(0,1), (1,0)},
    #               2 : {(2,0)}
    #                  }
    # }

    tree_coordinates: dict[Coord, dict[int, set[Coord]]] = {}

    n_rows = len(input_chart)

    for idx_row in range(n_rows):
        row = input_chart[idx_row]

        n_cols = len(row)
        for idx_col in range(n_cols):
            c = row[idx_col]

            if c == "#":
                # Add the new tree to coordinates
                _add_tree((idx_row, idx_col), tree_coordinates, debug)
                _find_tree_neighbours(
                    (idx_row, idx_col), input_chart, tree_coordinates, debug
                )

    number_squares: int = 0
    for neighbours in tree_coordinates.values():
        for v in neighbours.values():
            # Three neighbours of the same distance means one perfect square
            if len(v) == 3:
                number_squares += 1

    print(number_squares)


def read_input(path: Path):
    with open(path, "r") as file:
        return [line.strip() for line in file]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AoC 2026 day 3")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "data/input_mini.txt",
        help="puzzle input file (default: data/input_mini.txt)",
    )
    parser.add_argument("-d", "--debug", action="store_true", help="Run with debugging")
    return parser.parse_args()


def main():
    args = parse_args()
    input_chart: list[str] = read_input(args.input)
    if args.debug:
        print(f"input_chart = {input_chart}")
    find_squares(input_chart, args.debug)


if __name__ == "__main__":
    main()

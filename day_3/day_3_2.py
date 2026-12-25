import argparse
from itertools import combinations
from pathlib import Path

# Coordinates (row, col)
Coord = tuple[int, int]


def _euclidian_distance(from_node: Coord, to_node: Coord) -> int:
    return (from_node[0] - to_node[0]) ** 2 + (from_node[1] - to_node[1]) ** 2


def _is_square(nodes: set[Coord]) -> bool:
    """Verify that the 4 coordinates have equal sides and 90 degree corners"""

    if len(nodes) != 4:
        raise ValueError(f"Input coordinates are not 4, rather {len(nodes)}")

    d = sorted(
        _euclidian_distance(from_node, to_node)
        for from_node, to_node in combinations(nodes, 2)
    )

    # 4 equal sides + 2 equal diagonals, diagonal² == 2·side²
    return d[0] > 0 and d[0] == d[3] and d[4] == d[5] == 2 * d[0]


def _recursive_graph_step(
    root_node: Coord,
    distance: int,
    current_node: Coord,
    visted_nodes: set[Coord],
    tree_graph: dict[Coord, dict[int, set[Coord]]],
    recursion_level: int,
) -> list[frozenset[Coord]]:
    local_visted_nodes: set[Coord] = set(visted_nodes)
    local_visted_nodes.add(current_node)

    # Recursion STOP Condition!
    # If we find the original node at max recursion level we have a perfect square
    if recursion_level == 3:
        if root_node in tree_graph[current_node][distance] and _is_square(
            local_visted_nodes
        ):
            return [frozenset(local_visted_nodes)]
        else:
            return []

    # Recursion step!
    # Iterate over neighbours of the same distance
    square_list: list[frozenset[Coord]] = []
    same_distance_neighbours: list[Coord] = [
        node for node in tree_graph[current_node][distance] if node not in visted_nodes
    ]

    for node in same_distance_neighbours:
        child_square_list: list[frozenset[Coord]] = _recursive_graph_step(
            root_node,
            distance,
            node,
            local_visted_nodes,
            tree_graph,
            recursion_level + 1,
        )
        if child_square_list:
            for s in child_square_list:
                if s not in square_list:
                    square_list.append(s)

    return square_list


def _interate_graph_to_find_squares(
    tree_graph: dict[Coord, dict[int, set[Coord]]],
) -> list[frozenset[Coord]]:
    """DFS to find cycle"""

    squares: list[frozenset[Coord]] = []
    for from_node, v in tree_graph.items():
        for distance, neighbours in v.items():
            for n in neighbours:
                visited_nodes: set[Coord] = set()
                visited_nodes.add(from_node)
                square_list: list[frozenset[Coord]] = _recursive_graph_step(
                    from_node, distance, n, visited_nodes, tree_graph, 1
                )

                for s in square_list:
                    if s not in squares:
                        squares.append(s)

    return squares


def _build_tree_distance_graph(
    tree_coordinates: list[Coord], debug: bool
) -> dict[Coord, dict[int, set[Coord]]]:
    # Build a graph of trees where each key is a coordinate of a tree
    # with a value being a nested dict with neighbours (set[Coord]) at a distance (d)
    tree_graph: dict[Coord, dict[int, set[Coord]]] = {}
    for from_coord in tree_coordinates:
        if from_coord not in tree_graph:
            tree_graph[from_coord] = {}

        current_neighbour_graph: dict[int, set[Coord]] = tree_graph[from_coord]

        for to_coord in tree_coordinates:
            if from_coord != to_coord:
                # Manhattan Distance
                d: int = _euclidian_distance(
                    from_coord, to_coord
                )  # abs(from_coord[0]-to_coord[0]) + abs(from_coord[1] - to_coord[1])
                if debug:
                    print(f"{from_coord} -> {to_coord} d = {d}")

                if d not in current_neighbour_graph:
                    current_neighbour_graph[d] = set()

                # can create a square and should to be iterated upon
                current_neighbour_graph[d].add(to_coord)

    return tree_graph


def _get_tree_coordinates(input_chart: list[str]) -> list[Coord]:
    """Returns a list of coordinates for trees"""
    return [
        (i, j)
        for i in range(len(input_chart))
        for j in range(len(input_chart[i]))
        if input_chart[i][j] == "#"
    ]


def read_input(path: Path) -> list[str]:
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


def main() -> None:
    args = parse_args()
    input_chart: list[str] = read_input(args.input)
    if args.debug:
        print("Input:")
        for i in input_chart:
            print(i)

    tree_coordinates: list[Coord] = _get_tree_coordinates(input_chart)
    tree_distance_graph: dict[Coord, dict[int, set[Coord]]] = (
        _build_tree_distance_graph(tree_coordinates, args.debug)
    )
    squares: list[frozenset[Coord]] = _interate_graph_to_find_squares(
        tree_distance_graph
    )

    print("FINAL LIST OF SQUARES!")
    print(squares)
    print(f"Number of Squares: {len(squares)}")


if __name__ == "__main__":
    main()

import argparse
from collections import deque
from pathlib import Path


def dynamic_nodes_to_neighbour(
    target_nodes: set[int],
    verticies_graph: dict[int, set[int]],
) -> dict[int, int]:
    """Find the shortes path for each candidate node to any target_node given the verticies graph.

    Build it dynamically starting at the target nodes at the edges and buld inwards."""

    # Iter one, use neighbours of target_nodes
    node_distance_to_target: dict[int, int] = {}
    node_queue: deque = deque()

    # Target nodes are already on target -> 0 distance
    for c in target_nodes:
        node_distance_to_target[c] = 0
        # Append neighbours which have not been visited yet
        node_queue += [
            n for n in verticies_graph[c] if n not in node_distance_to_target
        ]

    print(f"nodes = {node_queue}")
    print(f"node_distance_to_target = {node_distance_to_target}")

    while node_queue:
        node: int = node_queue.popleft()

        # Already explored node
        if node in node_distance_to_target:
            continue

        # Get min distance + 1
        # THIS ASSUMES A PERFECT SQUARE SUCH THAT WHEN WE START AT THE EDHES EVERY STEP IS A STEP TOWARDS THE CENTER
        # If this does not hold a DFS is needed to explore all paths to the target verticies
        min_dist = (
            min(
                [
                    node_distance_to_target[ne]
                    for ne in verticies_graph[node]
                    if ne in node_distance_to_target
                ]
            )
            + 1
        )
        node_distance_to_target[node] = min_dist
        # Add new nodes
        node_queue += [
            n for n in verticies_graph[node] if n not in node_distance_to_target
        ]

    print(f"final: {node_distance_to_target}")
    return node_distance_to_target


def sort_nodes_by_nbr_of_neighbours(
    verticies_input: dict[int, set[int]],
) -> dict[int, set[int]]:
    neighbour_node_dict: dict[int, set[int]] = {}

    for k, v in verticies_input.items():
        nbr: int = len(v)
        if nbr not in neighbour_node_dict:
            neighbour_node_dict[nbr] = set()

        neighbour_node_dict[len(v)].add(k)

    return neighbour_node_dict


def build_complete_verticies_graph(
    verticies_input: dict[int, set[int]],
) -> dict[int, set[int]]:
    """The graph is not directional so build the graph both ways"""

    # Initialize as a copy
    verticies_graph = {k: v for k, v in verticies_input.items()}

    for k, v_set in verticies_input.items():
        for v in v_set:
            if not v in verticies_graph:
                verticies_graph[v] = set()

            verticies_graph[v].add(k)

    return verticies_graph


def read_input(path: Path) -> dict[int, set[int]]:
    with open(path, "r") as file:
        lines = [line.strip() for line in file]

    verticies = [l.split("-") for l in lines]

    verticies_dict: dict[int, set[int]] = {
        int(v[0]): set(map(int, v[1].split(","))) for v in verticies
    }
    verticies_graph = build_complete_verticies_graph(verticies_dict)
    return verticies_graph


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AoC 2026 day 6")
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).parent / "data/input_mini.txt",
        help="puzzle input file (default: data/input_mini.txt)",
    )
    parser.add_argument("-d", "--debug", action="store_true", help="Run with debugging")
    parser.add_argument(
        "-pt", "--part-two", action="store_true", help="Run part 2 of the solution"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    verticies_graph: dict[int, set[int]] = read_input(args.input)

    nbr_neighbour_graph: dict[int, set[int]] = sort_nodes_by_nbr_of_neighbours(
        verticies_graph
    )

    node_distance_to_target: dict[int, int] = dynamic_nodes_to_neighbour(
        target_nodes=nbr_neighbour_graph[2],
        verticies_graph=verticies_graph,
    )

    max_dist: int = max(v for v in node_distance_to_target.values())
    print(
        f"Center coordinate is : {next(k for k, v in node_distance_to_target.items() if v == max_dist)}"
    )


if __name__ == "__main__":
    main()

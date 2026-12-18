import argparse
from math import prod
from pathlib import Path


def read_input(path: Path) -> dict[int,int]:

        freq_count_dict : dict[int,int] = {}

        print(f"path = {path}")
        #with open(dir_path/'data/input_mini.txt', 'r') as file:
        with open(path, 'r') as file:
                for line_nbr, line in enumerate(file, start=1):
                        try:
                                key: int = int(line)
                        except ValueError as e:
                                raise ValueError(f"Line {line_nbr}: cannot parse {line!r} as an integer") from e

                        if key in freq_count_dict:
                                freq_count_dict[key] = freq_count_dict[key] + 1
                        else:
                                freq_count_dict[key] = 1
                        
        return freq_count_dict

def parse_args() -> argparse.Namespace:
        parser = argparse.ArgumentParser(description="AoC 2026 day 1")
        parser.add_argument(
                "input",
                nargs="?",
                type=Path,
                default=Path(__file__).parent / "data/input_mini.txt",
                help="puzzle input file (default: data/input_mini.txt)",
        )
        parser.add_argument("-l", "--least", action="store_true", help="multiply the least common values instead of the most common")
        parser.add_argument("-n", type=int, default=3, help="number of most common values to multiply")
        return parser.parse_args()

def multiple_most_common_values(freq_dict : dict[int,int], nbr_multiply : int , direction : bool = True) -> int:
        """
        True -> desc order
        False -> asc order
        """


        sorted_list = sorted(freq_dict.items(), key = lambda kv : kv[1], reverse=direction)

        if len(sorted_list) < nbr_multiply:
                 raise ValueError(f"Need at least {nbr_multiply} distinct values, got {len(sorted_list)}")

        if len(sorted_list) > nbr_multiply and sorted_list[nbr_multiply - 1][1] == sorted_list[nbr_multiply][1]:
                 raise ValueError(f"Tie at position {nbr_multiply}: {sorted_list[nbr_multiply - 1]} vs {sorted_list[nbr_multiply]}")

        return prod(k for k,_ in sorted_list[:nbr_multiply])

def main():

        args = parse_args()

        freq_count_dict : dict[int,int] = read_input(args.input)

        print(multiple_most_common_values(freq_count_dict, args.n, not args.least))



if __name__ == '__main__':
        main()
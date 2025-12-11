from typing import Dict, List, Set, Tuple

# Class: CrosswordSolution
# ***********************************
# A solution to a puzzle. Stores a grid with filled in numbers 1-9 for each open cell and Nones 
# for cells that do not have a value. Also contains a dictionary with the values of variables for 
# clues that have variable sums. You may add contents to this class if needed.
class CrosswordSolution:
    def __init__(self, grid: List[List[int]], variables: Dict[str, int]) -> None:
        self.grid = grid
        self.variables = variables
from typing import  Dict, List, Set
from crossword_solution import CrosswordSolution

# get_subset_sums function (stays here, outside the class)
def get_subset_sums(numbers: Set[int], target: int, len_required: int) -> List[Set[int]]:
    if len_required < 0:
        return []
    elif len(numbers) == 0 and target == 0 and len_required == 0:
        smallest_list = [set()]
        return smallest_list
    elif len(numbers) == 0 and target != 0:
        return []
    elif len(numbers) == 0 and len_required != 0:
        return []
    else:
        removed_num = numbers.pop()
        result_list = get_subset_sums(numbers, target - removed_num, len_required - 1)
        for s in result_list:
            s.add(removed_num)

        other_list = get_subset_sums(numbers, target, len_required)
        numbers.add(removed_num)

        return other_list + result_list

class MathCrosswordSolver:
    def __init__(self, clue_grid:List[List[List[str]]], clue_sums:Dict[str, int]) -> None:
        self.clue_grid = clue_grid
        self.clue_sums = clue_sums
        self.used_nums = {}
        self.addends_per_cell = {}
        self.cells_per_num = {}

        possible_nums = set([i for i in range(1, 10)])

        for key in self.clue_sums:
            self.used_nums[key] = set()
            self.cells_per_num[key] = 0

            num_at_key = self.clue_sums[key]
            # Will be properly set after counting cells
            self.addends_per_cell[key] = []

            for outer_list in self.clue_grid:
                for list_of_letters in outer_list:
                    if key in list_of_letters:
                        self.cells_per_num[key] += 1
        
        # Now that we know cells_per_num, calculate subset sums
        for key in self.clue_sums:
            num_at_key = self.clue_sums[key]
            self.addends_per_cell[key] = get_subset_sums(possible_nums.copy(), num_at_key, self.cells_per_num[key])

    # Helper Methods
    # ************************************************
    
    def get_next_position(self, row: int, col: int) -> tuple:
        """
        Returns the next cell position in the grid.
        Moves left-to-right, top-to-bottom (like reading).
        """
        next_col = col + 1
        next_row = row
        
        # If we've reached the end of the current row, move to next row
        if next_col >= len(self.clue_grid[row]):
            next_col = 0
            next_row = row + 1
        
        return (next_row, next_col)
    
    def is_valid_placement(self, row: int, col: int, num: int) -> bool:
        """
        Check if placing 'num' at position (row, col) is valid.
        A placement is valid if 'num' hasn't been used in any clue 
        that this cell participates in.
        """
        cell_clues = self.clue_grid[row][col]
        
        # For each clue (letter) this cell participates in
        for clue_letter in cell_clues:
            # Check if this number is already used in that clue
            if num in self.used_nums[clue_letter]:
                return False
        
        return True
    
    def get_valid_candidates(self, row: int, col: int) -> Set[int]:
        """
        OPTIMIZATION: Find numbers that could potentially work in this cell.
        Instead of trying all 1-9, we only try numbers that appear in valid 
        subset-sums for ALL clues this cell participates in.
        
        Returns a set of candidate numbers to try.
        """
        cell_clues = self.clue_grid[row][col]
        
        # If cell has no clues (shouldn't happen for non-blocked cells), return empty
        if not cell_clues:
            return set()
        
        # For each clue, find which numbers are still viable based on:
        # 1. What numbers have already been used in that clue
        # 2. What numbers appear in the remaining valid subset-sums
        
        candidates = None  # Will store intersection of all clue candidates
        
        for clue in cell_clues:
            clue_candidates = set()
            
            # Look at all possible subset-sums for this clue
            for subset in self.addends_per_cell[clue]:
                # Check if this subset is still viable:
                # A subset is viable if all used numbers are in it, 
                # and it still has room for unused numbers
                used_in_clue = self.used_nums[clue]
                
                # If used numbers are a subset of this combination
                if used_in_clue.issubset(subset):
                    # Add all unused numbers from this subset as candidates
                    remaining = subset - used_in_clue
                    clue_candidates.update(remaining)
            
            # Intersect with candidates from previous clues
            if candidates is None:
                candidates = clue_candidates
            else:
                candidates &= clue_candidates
        
        return candidates if candidates else set()
    
    def verify_solution(self, grid: List[List[int]]) -> bool:
        """
        Verify that the filled grid satisfies all clue sums.
        """
        # Check each clue
        for clue_letter, target_sum in self.clue_sums.items():
            actual_sum = 0
            
            # Sum all cells that participate in this clue
            for row in range(len(grid)):
                for col in range(len(grid[row])):
                    if clue_letter in self.clue_grid[row][col]:
                        if grid[row][col] is None:
                            return False
                        actual_sum += grid[row][col]
            
            # Check if sum matches target
            if actual_sum != target_sum:
                return False
        
        return True

    # solve (required as is)
    #**********************************************
    # Solves the puzzle. This is what the test cases will call, so do not change the signature. 
    # This is what we call a recursive wrapper function; it wraps around and calls the actual recursive method
    # after setting up anything that is needed for the recursion.
    # The find_all_solutions parameter tells you if you should exhaustively find all solutions 
    # or if you can return early after finding only one solution.
    #
    def solve(self, find_all_solutions=True) -> List[CrosswordSolution]:
        # Initialize an empty grid with the same dimensions
        grid = [[0 for _ in range(len(self.clue_grid[0]))] for _ in range(len(self.clue_grid))]
        
        # List to collect all solutions
        solutions = []
        
        # Start recursive solving from position (0, 0)
        self.solve_recursive(0, 0, grid, solutions, find_all_solutions)
        
        return solutions

    # solve_recursive (modify as needed)
    #**********************************************
    # Recursive function to solve the puzzle. Should be called from solve. 
    # Add whatever parameters and return value you need to solve the puzzle.
    #
    def solve_recursive(self, row: int, col: int, current_grid: List[List[int]], 
                       solutions: List[CrosswordSolution], find_all_solutions: bool) -> bool:
        """
        Recursively fills the grid using backtracking.
        
        Returns True if we should stop searching (found solution when find_all_solutions=False)
        """
        # Base Case 1: Reached end of grid - verify and save solution
        if row >= len(self.clue_grid):
            if self.verify_solution(current_grid):
                # Deep copy the grid for the solution
                solution_grid = [row[:] for row in current_grid]
                solutions.append(CrosswordSolution(solution_grid, {}))
                
                # If we only need one solution, signal to stop
                if not find_all_solutions:
                    return True
            return False
        
        # Get next position
        next_row, next_col = self.get_next_position(row, col)
        
        # Base Case 2: Current cell is blocked (empty list)
        if self.clue_grid[row][col] == []:
            current_grid[row][col] = None
            return self.solve_recursive(next_row, next_col, current_grid, solutions, find_all_solutions)
        
        # Recursive Case: Try placing valid numbers
        cell_clues = self.clue_grid[row][col]
        
        # OPTIMIZATION: Get smart candidates instead of trying all 1-9
        candidates = self.get_valid_candidates(row, col)
        
        # If no valid candidates, this path is dead - backtrack
        if not candidates:
            return False
        
        for num in candidates:
            if self.is_valid_placement(row, col, num):
                # PLACE: Add number to grid and mark as used
                current_grid[row][col] = num
                for clue in cell_clues:
                    self.used_nums[clue].add(num)
                
                # Recurse to next cell
                found_solution = self.solve_recursive(next_row, next_col, current_grid, solutions, find_all_solutions)
                
                # If we found a solution and only need one, stop early
                if found_solution and not find_all_solutions:
                    return True
                
                # BACKTRACK: Remove number and unmark
                for clue in cell_clues:
                    self.used_nums[clue].remove(num)
                current_grid[row][col] = 0
        
        return False
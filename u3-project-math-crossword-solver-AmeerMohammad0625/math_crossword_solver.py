from crossword_solution import CrosswordSolution
from subset_sums import *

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
            
            # Need to create an empty list for addends_per_cell at this particular identifier
            if self.clue_sums[key] is not None:
                self.addends_per_cell[key] = []
            else:
                # There won't be any subset sums if there isn't a hint at this position in the grid
                # We will use other optimizations in order to test numbers later
                self.addends_per_cell[key] = None

            for outer_list in self.clue_grid:
                for list_of_letters in outer_list:
                    if key in list_of_letters:
                        self.cells_per_num[key] += 1
        
        for key in self.clue_sums:
            if self.clue_sums[key] is not None:
                num_at_key = self.clue_sums[key]
                self.addends_per_cell[key] = get_subset_sums(possible_nums.copy(), num_at_key, self.cells_per_num[key])
    
    def get_next_position(self, row: int, column: int) -> tuple:
        # We automatically assume we are moving to the right
        next_column = column + 1
        # Our row temporarily stays the same
        next_row = row
        
        # If we're at the last column within a particular row
        if next_column >= len(self.clue_grid[row]):
            # Then we set our column back to zero, except we're one row lower now
            next_column = 0
            next_row = row + 1
        
        # Ultimately we're returning a tuple position of which cell to 
        # look at by reading left to right, top to bottom
        return (next_row, next_column)
    
    def is_valid_placement(self, row: int, col: int, num: int) -> bool:
        # Since our grid is a 2D array of arrays, the we need gather that list
        # cell_clues stores that list
        list_of_clues_in_cell = self.clue_grid[row][col]
        
        # We are traversing through the two letters that are within each cell from the grid
        for clue_letter in list_of_clues_in_cell:
            # We're going into the associated set from the instance variable dictionary
            # to see if a certian number that we're trying to use now has already been used
            used_nums_for_clue = self.used_nums[clue_letter]

            if num in used_nums_for_clue:
                return False
        
        # If num parameter isn't in that set, then we return true and this num can be used
        # (no repeats have occurred yet within that particular row or column)
        return True
    
    def get_valid_candidates(self, row: int, col: int) -> Set[int]:        
        # This variable just points to the clues that are associated with a particular cell
        # Since there are two hints per cell, it is obviously a list even by just looking at the 
        # clue_grid datatype
        list_of_clues_in_cell = self.clue_grid[row][col]
        
        # If there are no clues across and vertically for a certain cell, then we return an empty set
        if not list_of_clues_in_cell:
            return set()
        
        candidates = None
        
        # We are looking at the two hint that are associated with each cell
        for clue_letter in list_of_clues_in_cell:
            clue_candidates = set()

            used_nums_for_clue = self.used_nums[clue_letter]
            addends_for_clue = self.addends_per_cell[clue_letter]
            
            # If one of the hints for this cell is None (meaning no exact integer is associated with it)
            if self.clue_sums[clue_letter] is None:

                # Then we haven't used subset_sums for it. All we can do is try a difference 
                # of the set of numbers that have already been used and all numbers 1 through 9
                all_possible_nums = set(range(1, 10))
                clue_candidates = all_possible_nums.difference(used_nums_for_clue)

            else:
                # addends_for_clue is a dictionary item because the identifier points to a list of sets
                # We need to start by analyzing a single one of these sets
                for subset in addends_for_clue:
                    
                    # If the numbers we have begun using in this row/column is a subset of one of these subsets
                    if used_nums_for_clue.issubset(subset):
                        # Then we have to, for this instance of the backtracking, use the rest of this subset
                        remaining = subset.difference(used_nums_for_clue)
                        clue_candidates.update(remaining)
            
            # Intersect with candidates from previous clues
            if candidates is None:
                candidates = clue_candidates
            else:
                candidates.intersection_update(clue_candidates)
    
        if candidates:
            return candidates
        else:
            return set()
    
    def verify_solution(self, grid: List[List[int]]) -> bool:

        for clue_letter, target_sum in self.clue_sums.items():
            clue_sum = 0
            
            # Actually traversing through the cells to see if they, when added together, add to the needed sum
            for row in range(len(grid)):
                for col in range(len(grid[row])):
                    if clue_letter in self.clue_grid[row][col]:
                        elem  = grid[row][col]

                        if elem is None:
                            return False
                        clue_sum += elem
            
            # If the target sum for that cell is some actual integer value and whatever we've added to isn't that value, then return False
            if target_sum is not None:
                if clue_sum != target_sum:
                    return False

        # Otherwise, looks like we've managed to get target_sum = clue_sum and return True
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
        # Start by using 2D array traversal to create an empty copy of the CrossWord grid where each cell is zero and empty
        num_rows_clue_grid = len(self.clue_grid)
        num_cols_clue_grid = len(self.clue_grid[0])
        
        grid = []
        for row in range(num_rows_clue_grid):
            new_row = []
            for col in range(num_cols_clue_grid):
                new_row.append(0)
            grid.append(new_row)
        
        # This list will store all solution(s) to the crossword
        crossword_solutions = []

        # Crossword solutions is a parameter here that is constantly being updated as a byproduct of the recursion taking place
        # i.e. there is constant backtracking to make sure that a certain cell is filled due to hints, subset_sums, etc
        # We just return that list of solutions then
        self.solve_recursive(0, 0, grid, crossword_solutions, find_all_solutions)

        # Return that list of all solutions
        return crossword_solutions

    # solve_recursive (modify as needed)
    #**********************************************
    # Recursive function to solve the puzzle. Should be called from solve. 
    # Add whatever parameters and return value you need to solve the puzzle.
    #
    def solve_recursive(self, row: int, col: int, current_grid: List[List[int]], solutions: List[CrosswordSolution], find_all_solutions: bool) -> bool:
        
        # 1st base case: if we've reached the end of the grid, then we either return one or 
        # all solutions based on the value of the boolean parameter find_all_solutions
        if row >= len(self.clue_grid):
            if self.verify_solution(current_grid):
                # Copy the grid for the solution
                solution_grid = [row[:] for row in current_grid]
                
                # Calculate variable values (clues with None as target)
                variables = {}
                for clue_letter, target_sum in self.clue_sums.items():
                    if target_sum is None:  # This is a variable clue
                        variable_sum = 0
                        for r in range(len(current_grid)):
                            for c in range(len(current_grid[r])):
                                if clue_letter in self.clue_grid[r][c]:
                                    variable_sum += current_grid[r][c]
                        variables[clue_letter] = variable_sum
                
                # Adding one solution to the overall list of all solutions
                solutions.append(CrosswordSolution(solution_grid, variables))
                
                # Stop here if only one solution is needed
                if not find_all_solutions:
                    return True
            return False
        
        # Get next position
        next_row = self.get_next_position(row, col)[0]
        next_col = self.get_next_position(row, col)[1]
        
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
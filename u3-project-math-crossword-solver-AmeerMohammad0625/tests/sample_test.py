from typing import Dict, List
from unittest import TestCase
from crossword_solution import CrosswordSolution
from math_crossword_solver import *


class SampleTests(TestCase):
    
    def __init__(self, methodName: str = "runTest") -> None:
        super().__init__(methodName)

    def setUp(self) -> None:
        return super().setUp()
    
    def test_easy_2_by_2(self):
    
        clue_grid = [[["A", "C"], ["A", "D"]],
                     [["B", "C"], ["B", "D"]]]
        
        clue_sums = {"A":4, "B":7, "C":8, "D": 3}
      
        expected = [
            [3, 1],
            [5, 2]
            ]

        solver = MathCrosswordSolver(clue_grid, clue_sums)

        solution = solver.solve(find_all_solutions=False)
        self.assertEqual(len(solution), 1)
        self.assertEqual(expected, solution[0].grid)

    def test_easy_3_by_3(self):
    
        clue_grid = [[[],        ["A", "E"], ["A", "F"]],
                     [["B","D"], ["B", "E"], ["B", "F"]],
                     [["C","D"], ["C", "E"], []]]
        
        clue_sums = {"A":9, "B":16, "C":5, "D": 8, "E":6, "F":16}
      
        expected = [
            [None, 2, 7], 
            [6, 1, 9],
            [2, 3, None]]

        solver = MathCrosswordSolver(clue_grid, clue_sums)

        solution = solver.solve(find_all_solutions=False)
        self.assertEqual(len(solution), 1)
        self.assertEqual(expected, solution[0].grid)

    def test_easy_2_by_2_variable(self):
    
        clue_grid = [[["A", "C"], ["A", "D"]],
                            [["B", "C"], ["B", "D"]]]
        
        clue_sums = {"A":4, "B":7, "C":8, "D": None}
      
        expected = [
            [3, 1], 
            [5, 2]]

        solver = MathCrosswordSolver(clue_grid, clue_sums)

        solution = solver.solve(find_all_solutions=False)
        self.assertEqual(len(solution), 1)
        self.assertEqual(expected, solution[0].grid)
        self.assertEqual(3, solution[0].variables["D"])

    def test_subset_sums(self):
        range_of_nums = set(list(range(1, 10)))
        results = get_subset_sums(range_of_nums, 8, 3)

        self.assertEqual(len(results), 2, "There should be two sets of three addends that add up to 8")

        for result in results:
            if 5 in result:
                self.assertIn(2, result)
                self.assertIn(1, result)
            if 4 in result:
                self.assertIn(3, result)
                self.assertIn(1, result)

        results2 = get_subset_sums(range_of_nums, 15, 3)

        print(results2)

    def test_get_next_pos(self):
        # Not sure what to do if we've reached (x,y) = (2,2) because this means we're 
        # at the end of the grid. Will recursion handle this?

        clue_grid = [[[],        ["A", "E"], ["A", "F"]],
                     [["B","D"], ["B", "E"], ["B", "F"]],
                     [["C","D"], ["C", "E"], []]]
        
        clue_sums = {"A":9, "B":16, "C":5, "D": 8, "E":6, "F":16}

        solver = MathCrosswordSolver(clue_grid, clue_sums)

        method_result = solver.get_next_position(0, 2)
        expected_tuple = (1,0)

        # Testing if we'll move to the next row if we're at the last column of our current row; 
        # test case returned the expected tuple/coordinate pos. within the grid
        self.assertEqual(method_result, expected_tuple)

    def test_is_valid_placement(self):
        clue_grid = [[[],        ["A", "E"], ["A", "F"]],
                     [["B","D"], ["B", "E"], ["B", "F"]],
                     [["C","D"], ["C", "E"], []]]
        
        clue_sums = {"A":9, "B":16, "C":5, "D": 8, "E":6, "F":16}

        solver = MathCrosswordSolver(clue_grid, clue_sums)
        solver.used_nums["B"].add(6)

        # At this stage, all I'm doing is creating a constructor which automatically goes in and creates 
        # a dictionary for all numbers that have been used for a certain letter (upon instantiation of the class object).
        # So, I'm just adding 6 manually into row B to see if this method works to check the dictionary at that 
        # identifier of B and returns False when it realizes 6 has already been used once in this row.
        method_output = solver.is_valid_placement(1, 1, 6)
        self.assertEqual(method_output, False)

    def test_expert_no_variable_8_by_8(self):
            word_definitions = [[[], ['A', 'O'], ['B', 'O'], [], [], ['C', 'P'], ['D', 'P'], []],
                [['E', 'Q'], ['A', 'Q'], ['B', 'Q'], ['F', 'Q'], ['G', 'Q'], ['C', 'Q'], ['D', 'Q'], []],
                [['E', 'R'], ['A', 'R'], ['B', 'R'], ['F', 'R'], ['G', 'R'], [], ['D', 'S'], ['H', 'S']],
                [[], ['A', 'T'], ['B', 'T'], [], ['G', 'U'], ['I', 'U'], ['D', 'U'], ['H', 'U']],
                [['J', 'V'], ['A', 'V'], ['B', 'V'], ['K', 'V'], [], ['I', 'W'], ['D', 'W'], []],
                [['J', 'X'], ['A', 'X'], [], ['K', 'Y'], ['L', 'Y'], ['I', 'Y'], ['D', 'Y'], ['M', 'Y']],
                [[], ['A', 'Z'], ['N', 'Z'], ['K', 'Z'], ['L', 'Z'], ['I', 'Z'], ['D', 'Z'], ['M', 'Z']],
                [[], ['A', 'AA'], ['N', 'AA'], [], [], ['I', 'AB'], ['D', 'AB'], []]]

            word_sums = {'A': 36, 'B': 32, 'C': 10, 'D': 43, 'E': 12, 'F': 10, 'G': 24, 'H': 16, 'I': 17, 'J': 11, 'K': 18, 'L': 16, 'M': 9, 'N': 12, 'O': 9, 'P': 8, 'Q': 42, 'R': 17, 'S': 13, 'T': 11, 'U': 27, 'V': 16, 'W': 16, 'X': 16, 'Y': 31, 'Z': 35, 'AA': 13, 'AB': 12}
            expected = [[None, 2, 7, None, None, 7, 1, None], [8, 5, 6, 7, 9, 3, 4, None], [4, 1, 2, 3, 7, None, 6, 7], [None, 3, 8, None, 8, 3, 7, 9], [2, 4, 9, 1, None, 7, 9, None], [9, 7, None, 8, 9, 2, 5, 7], [None, 8, 5, 9, 7, 1, 3, 2], [None, 6, 7, None, None, 4, 8, None]]
            solver = MathCrosswordSolver(word_definitions, word_sums)
            solution = solver.solve(find_all_solutions=False)
            self.assertEqual(len(solution), 1)
            self.assertEqual(expected, solution[0].grid)

    def test_onenote_sample(self):
        clue_grid = [[["A", "G"], ["B", "G"], []        , ["D", "Q"], ["E", "Q"], ["F", "Q"],],
                     [["A", "H"], ["B", "H"], []        , ["D", "R"], ["E", "R"], ["F", "R"],],
                     [[]        , ["B", "I"], ["C", "I"], ["D", "I"], []        , []        ,],
                     [[]        , []        , ["C", "J"], ["D", "J"], ["O", "J"], []        ,],
                     [["M", "K"], ["N", "K"], ["C", "K"], []        , ["O", "S"], ["P", "S"],],
                     [["M", "L"], ["N", "L"], ["C", "L"], []        , ["O", "T"], ["P", "T"],]]
       
        clue_sums = {"A":8, "B":10, "C":22, "D":11, "E":17, "F":11, "G":11, "H":3, "I":7, "J":7, "K":18, "L":23, "M":8, "N":17, "O":12, "P":4, "Q":15, "R":21, "S":12, "T": 3}

        expected = [
            [6, 5, None, 3, 8, 4],
            [2, 1, None, 5, 9, 7],
            [None, 4, 2, 1, None, None],
            [None, None, 4, 2, 1, None],
            [2, 9, 7, None, 9, 3],
            [6, 8, 9, None, 2, 1]
        ]

        solver = MathCrosswordSolver(clue_grid, clue_sums)

        solution = solver.solve()
        self.assertEqual(len(solution), 1)
        self.assertEqual(expected, solution[0].grid)

    def test_expert_single_variable_8_by_8(self):
            word_definitions = [[[], ['A', 'O'], ['B', 'O'], [], [], ['C', 'P'], ['D', 'P'], []],
                [['E', 'Q'], ['A', 'Q'], ['B', 'Q'], ['F', 'Q'], ['G', 'Q'], ['C', 'Q'], ['D', 'Q'], []],
                [['E', 'R'], ['A', 'R'], ['B', 'R'], ['F', 'R'], ['G', 'R'], [], ['D', 'S'], ['H', 'S']],
                [[], ['A', 'T'], ['B', 'T'], [], ['G', 'U'], ['I', 'U'], ['D', 'U'], ['H', 'U']],
                [['J', 'V'], ['A', 'V'], ['B', 'V'], ['K', 'V'], [], ['I', 'W'], ['D', 'W'], []],
                [['J', 'X'], ['A', 'X'], [], ['K', 'Y'], ['L', 'Y'], ['I', 'Y'], ['D', 'Y'], ['M', 'Y']],
                [[], ['A', 'Z'], ['N', 'Z'], ['K', 'Z'], ['L', 'Z'], ['I', 'Z'], ['D', 'Z'], ['M', 'Z']],
                [[], ['A', 'AA'], ['N', 'AA'], [], [], ['I', 'AB'], ['D', 'AB'], []]]

            word_sums = {'A': None, 'B': 32, 'C': 10, 'D': 43, 'E': 12, 'F': 10, 'G': 24, 'H': 16, 'I': 17, 'J': 11, 'K': 18, 'L': 16, 'M': 9, 'N': 12, 'O': 9, 'P': 8, 'Q': 42, 'R': 17, 'S': 13, 'T': 11, 'U': 27, 'V': 16, 'W': 16, 'X': 16, 'Y': 31, 'Z': 35, 'AA': 13, 'AB': 12}
            expected = [[None, 2, 7, None, None, 7, 1, None], [8, 5, 6, 7, 9, 3, 4, None], [4, 1, 2, 3, 7, None, 6, 7], [None, 3, 8, None, 8, 3, 7, 9], [2, 4, 9, 1, None, 7, 9, None], [9, 7, None, 8, 9, 2, 5, 7], [None, 8, 5, 9, 7, 1, 3, 2], [None, 6, 7, None, None, 4, 8, None]]
            solver = MathCrosswordSolver(word_definitions, word_sums)
            solution = solver.solve()
            self.assertEqual(len(solution), 1)
            self.assertEqual(expected, solution[0].grid)
            self.assertEqual(36, solution[0].variables["A"])
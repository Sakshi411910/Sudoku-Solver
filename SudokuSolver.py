# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 11:39:10 2025

@author: admin
"""

# Sudoku Solver using Backtracking Search with User Input

def get_user_sudoku():
    """
    Prompts the user to input a 9x9 Sudoku grid.
    Returns the board as a list of lists.
    """
    print("-----------------------------------------------------")
    print("   Enter your 9x9 Sudoku puzzle (Use '0' for empty cells).")
    print("-----------------------------------------------------")
    
    board = []
    
    for i in range(9):
        while True:
            try:
                # Prompt for the current row
                row_input = input(f"Enter Row {i + 1} (9 digits, e.g., 530070000): ")
                
                # Input validation
                if len(row_input) != 9:
                    print("Error: Row must contain exactly 9 digits.")
                    continue
                
                # Convert the input string to a list of integers
                row = [int(digit) for digit in row_input]
                
                # Check for invalid characters (non-digits 0-9)
                if not all(0 <= digit <= 9 for digit in row):
                    print("Error: Only digits 0 through 9 are allowed.")
                    continue
                
                board.append(row)
                break
                
            except ValueError:
                print("Error: Invalid input. Please enter 9 continuous digits.")
                
    print("-----------------------------------------------------")
    return board

# ----------------- CSP SOLVER FUNCTIONS -----------------

def find_empty_cell(board):
    """
    Finds the next unassigned variable (empty cell).
    Returns (row, col) or None if the board is full.
    """
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None

def is_valid(board, row, col, num):
    """
    Consistency Check: Checks if placing 'num' at (row, col) is valid
    based on the Row, Column, and 3x3 Box constraints.
    """
    # 1. Row Constraint Check
    if num in board[row]:
        return False

    # 2. Column Constraint Check
    if num in [board[r][col] for r in range(9)]:
        return False

    # 3. Box Constraint Check (3x3 subgrid)
    box_start_row = row - row % 3
    box_start_col = col - col % 3
    for r in range(box_start_row, box_start_row + 3):
        for c in range(box_start_col, box_start_col + 3):
            if board[r][c] == num:
                return False
                
    return True

def solve(board):
    """
    The recursive Backtracking Search function.
    Returns True if a solution is found, False otherwise.
    """
    # Base Case: If the board is full, the puzzle is solved.
    empty_pos = find_empty_cell(board)
    if not empty_pos:
        return True

    row, col = empty_pos 

    # Iterate through the domain of values (1 to 9)
    for num in range(1, 10):
        
        # Consistency Check
        if is_valid(board, row, col, num):
            
            # Assignment
            board[row][col] = num
            
            # Recurse
            if solve(board):
                return True
                
            # Backtrack (Undo Assignment)
            board[row][col] = 0

    # Failure: No value works for this cell
    return False

def print_board(board):
    """Prints the Sudoku grid in a readable format."""
    for i, row in enumerate(board):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - -")
        for j, cell in enumerate(row):
            if j % 3 == 0 and j != 0:
                print("| ", end="")
            print(f"{cell if cell != 0 else '.'} ", end="") # Print '.' for 0
        print()

# ----------------- Execution -----------------

# Get the initial board from the user
initial_grid = get_user_sudoku()

print("\nInitial Sudoku Board:")
print_board(initial_grid)

# Check if the initial board itself is valid (optional but good practice)
# A simple check here is to ensure the given digits don't conflict, 
# but for simplicity, we rely on the solver to handle conflicts.

if solve(initial_grid):
    print("\n Sudoku Solved Successfully (using Backtracking Search):")
    print_board(initial_grid)
else:
    print("\n No solution exists for the provided Sudoku board.")
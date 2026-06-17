#include "Solver.h"
#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>

void clearScreen() {
#ifdef _WIN32
    system("cls");
#else
    system("clear");
#endif
}

int main() {
    std::vector<std::vector<int>> board = {
        {5, 3, 0, 0, 7, 0, 0, 0, 0},
        {6, 0, 0, 1, 9, 5, 0, 0, 0},
        {0, 9, 8, 0, 0, 0, 0, 6, 0},
        {8, 0, 0, 0, 6, 0, 0, 0, 3},
        {4, 0, 0, 8, 0, 3, 0, 0, 1},
        {7, 0, 0, 0, 2, 0, 0, 0, 6},
        {0, 6, 0, 0, 0, 0, 2, 8, 0},
        {0, 0, 0, 4, 1, 9, 0, 0, 5},
        {0, 0, 0, 0, 8, 0, 0, 7, 9}
    };

    std::string input;
    while (true) {
        clearScreen();
        std::cout << "Sudoku Game" << std::endl;
        SudokuSolver::printBoard(board);
        std::cout << "Enter 'solve' to see the solution, or 'exit' to quit: ";
        std::cin >> input;

        if (input == "solve") {
            if (SudokuSolver::solve(board)) {
                clearScreen();
                std::cout << "Solved Sudoku:" << std::endl;
                SudokuSolver::printBoard(board);
            } else {
                std::cout << "No solution exists." << std::endl;
            }
            break;
        } else if (input == "exit") {
            break;
        }
    }

    return 0;
}

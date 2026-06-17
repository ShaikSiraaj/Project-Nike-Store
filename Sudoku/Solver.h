#ifndef SUDOKU_SOLVER_H
#define SUDOKU_SOLVER_H

#include <vector>

class SudokuSolver {
public:
    static bool solve(std::vector<std::vector<int>>& board);
    static bool isValid(const std::vector<std::vector<int>>& board, int row, int col, int num);
    static void printBoard(const std::vector<std::vector<int>>& board);
};

#endif // SUDOKU_SOLVER_H

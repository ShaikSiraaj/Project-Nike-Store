CXX = g++
CXXFLAGS = -Wall -std=c++11

all: sudoku

sudoku: Game.o Solver.o
	$(CXX) $(CXXFLAGS) -o sudoku Game.o Solver.o

Game.o: Game.cpp Solver.h
	$(CXX) $(CXXFLAGS) -c Game.cpp

Solver.o: Solver.cpp Solver.h
	$(CXX) $(CXXFLAGS) -c Solver.cpp

clean:
	rm -f *.o sudoku

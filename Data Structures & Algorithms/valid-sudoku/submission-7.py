class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        grid = dict()

        #validate row
        for r in range(9):
            sets = set()
            for c in range(9):
                tmp = board[r][c]
                if tmp != "." and tmp in sets:
                    return False
                else:
                    sets.add(tmp)
        
        #validate col
        for r in range(9):
            sets = set()
            for c in range(9):
                tmp = board[c][r]
                if tmp != "." and tmp in sets:
                    return False
                else:
                    sets.add(tmp)
        
        #validate 9 3x3 matrix in a the sudoku
        for i in range(9):
            for j in range(9):
                element = board[i][j]
                if (i//3, j//3) not in grid:
                    grid[(i//3,j//3)] = set()
                if element != "." and element in grid[(i//3,j//3)]:
                    return False
                else:
                    grid[(i//3,j//3)].add(element)
        return True
                
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
            
            
            grid = dict()

            for i in range(9):
                row = set()
                for j in range(9):
                    tmp = board[i][j]
                    if  tmp != "." and tmp in row:
                        return False
                    else:
                        row.add(board[i][j])
            
            for i in range(9):
                col = set()
                for j in range(9):
                    tmp =  board[j][i]
                    if tmp != "." and tmp in col:
                        return False
                    else:
                        col.add(board[j][i])

            for i in range(9):
                for j in range(9):
                    tmp = board[i][j]
                    if (i // 3, j // 3) not in grid:
                        grid[(i // 3, j // 3)] = set()
                    if (tmp != "." and tmp in grid[(i // 3 , j // 3)]):
                        return False
                    else:
                        grid[(i // 3 , j // 3)].add(tmp)

            return True    
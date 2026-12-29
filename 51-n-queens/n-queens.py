class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        res = []
        cols = set()
        posdia = set()
        negdia = set()
        board = [['.'] * n for _ in range(n)]


        def back(i, board):
            if i == n:
                res.append(["".join(row) for row in board])
                return

            for j in range(n):
                if j in cols or i+j in posdia or i-j in negdia:
                    continue

                cols.add(j)
                posdia.add(i+j)
                negdia.add(i-j)
                board[i][j] = 'Q'

                back(i+1, board)
            

                cols.remove(j)
                posdia.remove(i+j)
                negdia.remove(i-j)
                board[i][j] = '.'


        back(0, board)
        return res



            

            
        
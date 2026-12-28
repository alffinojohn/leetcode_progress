class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        visited = set()
        rows = len(board)
        cols = len(board[0])

        def back(i, j, num):
            if num == len(word):
                return True

            if i < 0 or i >= rows:
                return False

            if j < 0 or j >= cols:
                return False

            if (i,j) in visited:
                return False

            if board[i][j] != word[num]:
                return False

            visited.add((i,j))
            num += 1

            found =  (
                back(i+1,j,num) or
                back(i-1,j,num) or
                back(i,j+1,num) or
                back(i,j-1,num)                
            )

            visited.remove((i,j))
            return found

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0]:
                    if back(r,c, 0):
                        return True

        return False


            

            

        
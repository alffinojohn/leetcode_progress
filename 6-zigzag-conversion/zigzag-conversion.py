class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        rows = [""] * numRows
        currRow = 0
        direction = 1
        
        for i in range(len(s)):
            rows[currRow] += s[i]

            currRow += direction

            if currRow == 0:
                direction = 1
            elif currRow == numRows-1:
                direction = -1

        return "".join(rows)


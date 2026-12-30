class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res = []

        def back(openB, closeB, curr):
            if closeB == n:
                res.append(curr)
                return

            if openB < n:
                back(openB+1, closeB, curr + "(")

            if closeB < openB:
                back(openB, closeB+1, curr + ")")

        back(0,0,'')
        return res

        
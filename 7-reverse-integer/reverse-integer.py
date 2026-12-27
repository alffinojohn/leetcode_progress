class Solution:
    def reverse(self, x: int) -> int:
        rev_num = str(abs(x))[::-1]

        max_limit = 2**31 -1
        max_limit = str(max_limit)

        if rev_num > max_limit and len(rev_num) == 10:
            return 0

        rev_num = int(rev_num)

        if x < 0:
            rev_num = -rev_num

        return rev_num
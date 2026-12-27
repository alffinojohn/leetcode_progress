class Solution:
    def reverse(self, x: int) -> int:
        rev = 0
        sign = -1 if x < 0 else 1
        x = abs(x)

        while x > 0:
            val = x % 10

            if rev > (2**31-1) // 10:
                return 0
                
            rev = rev * 10 + val

            x //= 10

        rev = sign * rev

        if rev > 2**31-1 or rev < -2**31:
            return 0

        return rev
class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        maxInt = 2**31 -1
        reverseInt = 0

        while x > 0:
            if reverseInt * 10 > maxInt:
                return 0

            reverseInt = reverseInt * 10 + (x % 10)
            x //= 10

        
        reverseInt *= sign
        if reverseInt < (-2**31) or reverseInt > maxInt:
            return 0

        return reverseInt
            




        
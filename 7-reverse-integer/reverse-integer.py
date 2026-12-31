class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        maxInt = 2**31 - 1
        minInt = -2**31
        

        while x > 0:
            if rev > maxInt // 10:
                return 0

            rev = rev * 10 + (x % 10)

            x //= 10

        rev *= sign

        if rev > maxInt or rev < minInt:
            return 0
        return rev



            

            
            

        
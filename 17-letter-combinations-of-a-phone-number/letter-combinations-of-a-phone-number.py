class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        phone = {
            2: 'abc',
            3: 'def',
            4: 'ghi',
            5: 'jkl',
            6: 'mno',
            7: 'pqrs',
            8: 'tuv',
            9: 'wxyz'
        }

        res = []

        def back(i,curr):
            if i == len(digits):
                res.append(curr)
                return
            
            for letter in phone[int(digits[i])]:
                back(i+1, curr + letter)

        
        back(0, "")
        return res


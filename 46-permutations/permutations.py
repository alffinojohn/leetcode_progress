class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        res = []

        def back(i,curr):
            if i == len(nums):
                res.append(curr)
                return

            for num in nums:
                if num not in curr:
                    back(i+1, curr + [num])


        back(0, [])
        return res

            

            

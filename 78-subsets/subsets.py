class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def back(i, curr):
            res.append(curr)

            for j in range(i, len(nums)):
                back(j+1, curr + [nums[j]])

        
        back(0, [])
        return res
        
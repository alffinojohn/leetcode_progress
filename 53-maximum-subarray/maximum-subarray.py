class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        l = 0
        total = 0
        maxSum = nums[0]

        while l < len(nums):
            if total < 0:
                total = 0

            total += nums[l]
            maxSum = max(maxSum, total)
            l += 1

        return maxSum


        
        

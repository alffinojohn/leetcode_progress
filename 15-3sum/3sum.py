class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        # -4, -1, -1, 0, 1, 2

        for i in range(len(nums)):
            l = i + 1
            r = len(nums) -1

            if nums[i] > 0: 
                return res

            if i > 0 and nums[i] == nums[i-1]:
                continue

            while l < r:
                total = nums[l] + nums[r] + nums[i]
                if total == 0:
                    res.append([nums[l], nums[r], nums[i]])
                    r -= 1
                    l += 1
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1
                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                elif total > 0:
                    r -= 1
            
                else:
                    l += 1

        return res








        
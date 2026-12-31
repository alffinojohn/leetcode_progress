class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        minClosest = float('-inf')

        for i in range(len(nums)):
            l = i + 1
            r = len(nums)-1

            while l < r:
                total = nums[i] + nums[l] + nums[r]
                if abs(total - target) < abs(minClosest - target):
                        minClosest = total

                if total == target:
                    return total

                
                elif total > target:
                    r -= 1
                else:
                    l += 1

        return minClosest if minClosest != float('-inf') else -1







        
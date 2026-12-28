class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        def back(i, curr, total):
            if total == target:
                res.append(curr)
                return

            if total > target:
                return

            for j in range(i, len(candidates)):
                back(j, curr + [candidates[j]], total +candidates[j] )

        
        back(0, [], 0)
        return res

        

        
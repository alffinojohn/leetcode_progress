class Solution:
    def canReach(self, arr: list[int], start: int) -> bool:
        visited = set()
        
        def back(i):
            if i < 0 or i >= len(arr):
                return False
                
            if arr[i] == 0:
                return True

            if i in visited:
                return False

            visited.add(i)

            found = (
                back(i + arr[i]) or back(i- arr[i])
            )

            visited.remove(i)
            return found

        
        return back(start)


            
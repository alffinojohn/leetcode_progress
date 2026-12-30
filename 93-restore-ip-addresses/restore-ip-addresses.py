class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        res = []

        def dfs(i,curr):
            if len(curr) == 4:
                if i == len(s):
                    res.append(".".join(curr))
                    return

            for j in range(i, min(i+3, len(s))):
                segment = s[i:j+1]

                if len(segment) > 1 and segment[0] == '0':
                    continue
                
                if int(segment) > 255:
                    continue

                dfs(j+1, curr + [segment])


        dfs(0, [])
        return res



            

        
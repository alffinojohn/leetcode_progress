class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxString = ""

        for i in range(len(s)):
            l = i
            r = i

            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    length = r - l +1
                    if length > len(maxString):
                        maxString = s[l:r+1]
                    l -= 1
                    r += 1

                else:
                    break

            l = i
            r = i+1
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    length = r - l +1
                    if length > len(maxString):
                        maxString = s[l:r+1]
                    l -= 1
                    r += 1

                else:
                    break


        return maxString

                    



        
        
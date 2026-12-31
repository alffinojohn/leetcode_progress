class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxWord = ""

        for i in range(len(s)):
            l = i
            r = i
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    if len(maxWord) < (r-l+1):
                        maxWord = s[l:r+1]
                    l -= 1
                    r += 1
                else:
                    break

            l = i
            r = i + 1
            while l >= 0 and r < len(s):
                if s[l] == s[r]:
                    if len(maxWord) < (r-l+1):
                        maxWord = s[l:r+1]

                    l -= 1
                    r += 1
                else:
                    break

        return maxWord

                

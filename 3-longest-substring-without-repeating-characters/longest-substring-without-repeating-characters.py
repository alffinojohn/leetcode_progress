class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        letters = set()
        l = 0
        maxLen = 0

        for i in range(len(s)):
            while s[i] in letters:
                letters.remove(s[l])
                l += 1

            letters.add(s[i])
            length = i-l+1
            maxLen = max(maxLen, length)


        return maxLen

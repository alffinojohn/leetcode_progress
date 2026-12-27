class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        look = set()
        left = 0
        length = 0

        for i in range(len(s)):
            while s[i] in look:
                look.remove(s[left])
                left += 1
            look.add(s[i])
            newLen = i - left + 1
            length = max(newLen, length)


        return length


            



            
            
        




            
                



        
        



            

        
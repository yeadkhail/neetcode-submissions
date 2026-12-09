class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        res = 0
        ispresent = set()
        for r in range(len(s)):
            while s[r] in ispresent:
                ispresent.remove(s[l])
                l += 1
                
            ispresent.add(s[r])
            res = max(res, r-l+1)



        return res
            
        
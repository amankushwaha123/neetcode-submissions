class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = r = 0
        d={}
        maxl = 0
        while(r<len(s)):
            if s[r] in d:
                l = max(l,d[s[r]]+1)
            maxl = max(maxl,r-l+1)
            d[s[r]] = r
            r += 1
        return maxl

        
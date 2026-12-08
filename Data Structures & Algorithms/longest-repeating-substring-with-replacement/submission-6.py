class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        d = {}
        maxc = 0
        maxl = 0
        while(r<len(s)):
            if s[r] not in d:
                d[s[r]] = 1
            else:
                d[s[r]] += 1 
            maxc = max(d[s[r]],maxc)
            while((((r-l+1)-maxc) > k)):
                d[s[l]] -= 1
                maxc = max(d.values())
                l += 1
            maxl = max((r-l+1),maxl)
            r += 1
        return maxl
        
        
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t):
            return ""
        else:
            i = j = 0
            strtindx = -1 
            news = ""
            cnt = len(t)
            lng = float("inf")
            nc = 0
            hsh = [0]*256
            for k in t:
                hsh[ord(k)] += 1      
            while(j < len(s)):
                if hsh[ord(s[j])] >0:
                    nc += 1
                hsh[ord(s[j])] -= 1
                while(nc == cnt and i<=j):
                    if ((j-i+1) < lng):
                        lng = j-i+1
                        strtindx = i
                        news = s[strtindx:j+1]
                    hsh[(ord(s[i]))] += 1
                    if(hsh[(ord(s[i]))] > 0 and i<j):
                        nc -= 1
                    i += 1
                j += 1
            if strtindx == -1:
                return "" 
            else:
                return news
        
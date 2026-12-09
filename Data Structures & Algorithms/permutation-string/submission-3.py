class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        r = len(s1)-1
        freq = [0]*26
        wfreq = [0]*26
        for i in s1:
            freq[ord(i)-ord('a')] += 1
        if (len(s1) <= len(s2)):
            for i in range(len(s1)):
                wfreq[ord(s2[i])-ord('a')] += 1
        while(r < len(s2)):
            if(wfreq == freq):
                return True
            wfreq[ord(s2[l])-ord('a')] -= 1
            l += 1
            r += 1
            if(r == len(s2)):
                break
            else:
                wfreq[ord(s2[r])-ord('a')] += 1
        return False
        

        

        
        
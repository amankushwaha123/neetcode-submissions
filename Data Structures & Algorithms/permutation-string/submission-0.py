class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = [0]*26
        for i in s1:
            freq[ord(i)-ord('a')] += 1
        for i in range((len(s2)-len(s1))+1):
            wfreq = [0]*26
            for j in range(i,i+len(s1)):
                wfreq[ord(s2[j])-ord('a')] += 1
            if(freq == wfreq):
                return True
        return False


      

        
        
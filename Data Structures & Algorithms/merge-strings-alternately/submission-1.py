class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l1 = l2 = 0
        news = ""
        while(l1 < len(word1) and l2<len(word2)):
            news += word1[l1]
            news += word2[l2]
            l1 += 1
            l2 += 1
        if(len(word1) > len(word2)):
            news += word1[l1::]
        elif(len(word2) > len(word1)):
            news += word2[l2::]
        return news

            
        
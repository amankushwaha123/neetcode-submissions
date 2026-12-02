class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        res = []
        for i in strs:
            hsh = [0]*26
            for j in i:
                indx = ord(j)-ord('a')
                hsh[indx] += 1
            t = tuple(hsh)
            d.setdefault(t,[]).append(i)
        for i in d:
            res.append(d[i])
        return res
        

        
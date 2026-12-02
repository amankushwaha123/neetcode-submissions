class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lst = []
        res = []
        for i,j in enumerate(nums):
            lst.append((i,j))
        lst.sort(key=lambda x:x[1])
        l = 0
        r = len(lst)-1
        while(l<r):
            if (lst[l][1] + lst[r][1] == target):
                res.append(min(lst[l][0],lst[r][0]))
                res.append(max(lst[r][0],lst[l][0]))
                return res
            elif (lst[l][1] + lst[r][1] < target):
                l += 1
            else:
                r -= 1

                
        
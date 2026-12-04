class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        i =0
        while (i<len(nums)-2):
            if nums[i] > 0: # as soon as +ve number we get then break
                break
            # handling left duplicate value 
            if i>0 and nums[i] == nums[i-1]:
                i += 1
                continue
            l = i+1
            r = len(nums)-1 
            while l < r:
                if nums[i]+nums[l]+nums[r] > 0:
                    r -= 1
                elif nums[i]+nums[l]+nums[r] < 0:
                    l += 1
                else:
                    lst = [nums[i],nums[l],nums[r]]
                    res.append(lst)
                    l += 1
                    r -= 1
                    # handles right duplicate value
                    while nums[r]==nums[r+1] and l<r:
                        r -= 1
            i += 1
        return res
        
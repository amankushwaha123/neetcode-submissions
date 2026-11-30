class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        l = 0
        r = len(nums)-1
        seen = set() #nums=[1,2,3,4]
        while(l < r):
            if ((nums[l] in seen) or (nums[r] in seen) or nums[l]==nums[r]):
                return True
            seen.add(nums[l])
            seen.add(nums[r])
            l += 1
            r -= 1
        return False
        
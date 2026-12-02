class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indices = {}
        res = []
        for i,num in enumerate(nums):
            if target - num in indices and indices[target-num] != i:
                res.append(indices[target-num])
                res.append(i)
                return res
            indices[num] = i
 
        
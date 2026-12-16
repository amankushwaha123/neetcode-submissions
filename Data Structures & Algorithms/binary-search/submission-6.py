class Solution:
    def search(self, nums: List[int], target: int) -> int:
        return self.binsearch(nums, target, 0, len(nums) - 1)
        
    def binsearch(self,nums,target,st,end):
        if(st > end):
            return -1
        m = (st+end)//2
        if(nums[m] > target):
            return self.binsearch(nums,target,st,m-1)  
        elif(nums[m] < target):
            return self.binsearch(nums,target,m+1,end)
        else:
            return m

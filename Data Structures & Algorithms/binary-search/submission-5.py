class Solution:
    def search(self, nums: List[int], target: int) -> int:
        st = 0
        end = len(nums)-1
        while(st<=end):
            m = (st+end)//2
            if(nums[m] > target):
                end = m-1
            elif(nums[m] < target):
                st = m+1
            else:
                return m
        return -1

        
        
class Solution:
    def findMin(self, nums: List[int]) -> int:
        min_num = float("inf")
        strt = 0
        end = len(nums)-1
        while(strt <= end):
            if nums[strt] < nums[end]:
                min_num = min(min_num,nums[strt])
                break
            mid = (strt+end)//2  
            min_num = min(min_num,nums[mid])
            if(nums[mid] >= nums[strt]):
                strt = mid+1
            else:
                end = mid-1
        return min_num



        
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        st = 0
        end = len(nums)-1
        while(st<=end):
            mid = st+(end-st)//2
            if nums[mid] == target:
                return mid
            if (nums[end] >= nums[mid]): #that means right part is sorted
                if (nums[mid]<= target <=nums[end]): # check if target lies in right sorted array 
                    st = mid+1
                else:
                    end = mid-1
            else:
                if(nums[st]<=target<=nums[mid]):
                    end = mid-1
                else:
                    st = mid+1
        return -1
                 
           
        
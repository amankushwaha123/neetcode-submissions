class Solution:
    def search(self, nums: List[int], target: int) -> int:
        i = 0
        j = len(nums)-1
        while(i<=j or j>=i):
            if(nums[i] == target):
                return i
            elif(nums[j] == target):
                return j
            elif(nums[i] < target):
                i += 1
            else:
                j -= 1
        return -1

        
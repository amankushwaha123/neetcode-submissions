class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers)-1
        lst = [0]*2 #b'coz i have to use O(1) space
        while l < r:
            if (numbers[l]+numbers[r] == target):
                    lst[0] = l+1
                    lst[1] = r+1
                    return lst
            elif numbers[l]+numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1

        
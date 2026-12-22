class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        for i in nums2:
            nums1.append(i)
        nums1.sort()
        st = 0
        end = len(nums1)
        if len(nums1) % 2 == 0:
            mid =  (st+end)//2
            median = (nums1[mid]+nums1[mid-1])/2
        else:
            mid = (st+end)//2
            median = nums1[mid]
        return median

        
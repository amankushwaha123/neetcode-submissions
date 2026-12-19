#binary search
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = 1
        high = max(piles)
        # k = []
        min_hr_to_eat = float("inf")
        min_k = float("inf")
        # for i in range(1,high+1):
        #     k.append(i)
        while(low <= high):
            mid = (low+high)//2
            hr_to_eat = 0
            for i in range(len(piles)):
                hr_to_eat += math.ceil(piles[i]/mid)
            if (hr_to_eat <= h):
                min_k = min(min_k,mid)
                high = mid-1
            else:
                low = mid+1
        return min_k



        
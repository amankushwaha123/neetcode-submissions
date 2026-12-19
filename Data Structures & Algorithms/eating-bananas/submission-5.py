# binary search recursive
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        return self.findBanana(piles,h,1,max(piles))
    
    def findBanana(self, piles, h, low, high):
        if (low > high):
            return low
        mid = (low+high)//2
        hr_to_eat = 0
        for i in range(len(piles)):
            hr_to_eat += math.ceil(piles[i]/mid)
        if (hr_to_eat <= h):
    
            return self.findBanana(piles,h,low,mid-1)
        else:
            return self.findBanana(piles,h,mid+1,high)
        
        
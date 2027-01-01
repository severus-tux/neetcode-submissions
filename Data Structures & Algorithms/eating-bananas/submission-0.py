class Solution:
    def kokoCanEat(self, piles: List[int], h: int, rate: int) -> bool:
        elapsed = sum((pile + rate -1) // rate for pile in piles)
        return elapsed <= h
        
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low = (sum(piles) + h -1) // h
        high = max(piles)
 
        while low <= high:
            mid = (low + high) // 2
            if self.kokoCanEat(piles, h, mid):
                high = mid - 1
            else:
                low = mid + 1

        return low

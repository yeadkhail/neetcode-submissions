class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        l = 1
        r = piles[-1]
        import math
        while l<=r:
            mid = (l + r)//2
            count = 0

            for i in piles:
                count += math.ceil(i/mid)
            if count > h:
                l = mid + 1
            else:
                r = mid - 1
        
        return l
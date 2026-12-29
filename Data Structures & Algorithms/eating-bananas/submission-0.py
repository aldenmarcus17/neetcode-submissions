class Solution:
    def timeTake(self, piles: List[int], k: int) -> int:
        time = 0
        for pile in piles:
            if pile <= k:
                time += 1
            else:
                time += pile // k
                if pile % k > 0:
                    time += 1

        return time

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        biggestPile = max(piles)

        l, r = 1, biggestPile
        currK = 0

        while l <= r:
            mid = l + (r - l) // 2

            time = self.timeTake(piles, mid)

            if time > h:
                l = mid + 1
            else:
                currK = mid
                r = mid - 1
        
        return currK
            

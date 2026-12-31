import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        cpy = nums.copy()
        heapq.heapify(cpy)

        while len(cpy) > k:
            heapq.heappop(cpy)
        
        return cpy[0]
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        cost = cost + [0]
        prev2, prev1 = cost[0], cost[1]

        for n in range(2, len(cost)):
            prev2, prev1 = prev1, min(prev1, prev2) + cost[n]
        
        return prev1

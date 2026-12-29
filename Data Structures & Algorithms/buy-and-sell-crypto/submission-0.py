class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxsofar = prices[len(prices) - 1]
        res = 0

        i = len(prices) - 2
        while i >= 0:
            res = max(maxsofar - prices[i], res)
            maxsofar = max(maxsofar, prices[i])
            i -= 1

        return res


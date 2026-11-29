class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        buyNext, sellNext, buyNext2 = 0, 0, 0

        for i in range(n - 1, -1, -1):
            buy = max(sellNext - prices[i], buyNext)
            sell = max(buyNext2 + prices[i], sellNext)
            buyNext, sellNext, buyNext2 = buy, sell, buyNext
            
        return buyNext
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = float('inf')
        best= 0
        for price in prices:
            minPrice= min(price,minPrice)
            profit = price-minPrice
            best= max(best,profit)

        return best




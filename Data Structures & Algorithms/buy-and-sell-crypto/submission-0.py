class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = 1000
        maxpro = 0

        for i in range(len(prices)):
            if prices[i] < minimum:
                minimum = prices[i]
            profit = prices[i] - minimum
            if profit > maxpro:
                maxpro = profit
        
        return maxpro
    
        
        
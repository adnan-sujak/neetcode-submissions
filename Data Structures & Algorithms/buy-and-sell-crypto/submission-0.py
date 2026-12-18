class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1 #init right at 1 becz we cant buy and sell on the same day

        max_profit = 0

        while right < len(prices):
            if prices[left] < prices[right]: # check if trans is profitable
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            else:
                left = right # move the buying pointer if we find a cheaper price
            right +=1
        
        return max_profit
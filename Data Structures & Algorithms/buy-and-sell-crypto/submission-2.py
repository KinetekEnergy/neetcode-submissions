class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0

        # traverse the array backwards
        i = len(prices) - 1
        while i >= 0:
            # find the biggest number we've seen yet
            # biggest current number - current number = profit
            currentVal = prices[i]
            profit = max(prices[i:len(prices)]) - currentVal

            if profit > maxProfit:
                maxProfit = profit

            i -= 1

        return maxProfit
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = prices[0]
        Max = 0
        for right in prices:
            if right > left:
                Max = max(right - left, Max)
            elif right < left:
                left = right
        return Max
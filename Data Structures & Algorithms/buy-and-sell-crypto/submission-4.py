from collections import deque
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 2:
            return 0
        deque_prices = deque(prices)
        left=deque_prices.popleft()
        Max=0
        while deque_prices:
            right=deque_prices.popleft()
            if right>left:
                Max=max(right-left,Max)
            elif right<left:
                left=right
        return Max


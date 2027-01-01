class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit_before_yesterday = 0
        profit_no_stock = 0
        profit_holding_stock = float('-inf')

        for price in prices:
            old_profit_no_stock = profit_no_stock

            profit_no_stock = max(
                profit_no_stock,
                profit_holding_stock + price
            )

            profit_holding_stock = max(
                profit_holding_stock,
                profit_before_yesterday - price
            )

            profit_before_yesterday = old_profit_no_stock

        return profit_no_stock

class Solution(object):
    def maximumWealth(self, accounts):
        maximum = 0

        for money in accounts:
            total = sum(money)
            maximum = max(maximum, total)

        return maximum
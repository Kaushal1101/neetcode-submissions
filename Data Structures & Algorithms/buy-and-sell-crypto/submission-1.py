class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
        Create a stack
        If lower price avail, always pop out and replace (lower price to buy)
        If higher price, keep it in stack (higher price to sell)
        '''
        stack = []
        profit = 0

        for p in prices:
            while stack and stack[-1] > p:
                profit = max(profit, stack[-1] - stack[0])
                stack.pop()
            
            stack.append(p)
        
        return max(profit, stack[-1] - stack[0])
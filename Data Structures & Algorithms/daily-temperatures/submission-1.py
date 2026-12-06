class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = [] # Stores [temp, index]
        ans = [0 for _ in temperatures]

        for day, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                prev_day = stack.pop()[1]
                ans[prev_day] = day - prev_day
            
            stack.append([temp, day])
        
        
        return ans


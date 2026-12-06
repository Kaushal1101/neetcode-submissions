class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        mono_stack = deque()

        for i in range(k):
            while mono_stack and nums[i] > mono_stack[-1]:
                mono_stack.pop()

            mono_stack.append(nums[i])
        
        ans = [mono_stack[0]]
        
        left, right = 0, k
        while right < len(nums):
            if mono_stack[0] == nums[left]:
                mono_stack.popleft()
            
            while mono_stack and nums[right] > mono_stack[-1]:
                mono_stack.pop()
            
            mono_stack.append(nums[right])
            ans.append(mono_stack[0])
            right += 1
            left += 1

        
        return ans


        
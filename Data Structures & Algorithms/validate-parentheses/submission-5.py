class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        open_brackets = {"{": "}", "(": ")", "[": "]"}

        for b in s:
            if b in open_brackets:
                stack.append(b)
            else:
                if not stack or open_brackets[stack[-1]] != b:
                    return False
                else:
                    stack.pop()
        
        return not stack
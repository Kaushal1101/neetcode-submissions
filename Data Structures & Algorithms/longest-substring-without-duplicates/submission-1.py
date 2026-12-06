class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left, right = 0, 1
        longest = 0
        length = len(s)

        if length < 2:
            return length

        window = set()
        window.add(s[left])

        while right < length:
            if s[right] in window:
                longest = max(longest, right - left)
                while s[right] in window:
                    window.remove(s[left])
                    left += 1
            
            window.add(s[right])
            right += 1
        
        return max(longest, right - left)

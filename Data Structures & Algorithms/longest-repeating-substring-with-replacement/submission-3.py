class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        Left and right pointers
        Keep track of 3 things:
        1. Total / window size (simple right - left)
        2. Char count (hash map)
        3. Most freq char

        Steps
        1. As right pointer progresses, we add the char to count table. 
        2. Then check if char new freq is greater than current max freq. If so, replace it
        3. Then check if total - max freq is greater than k.
        4. If not greater, simple continue
        5. If greater, save best answer, then shrink window (moving left) until valid
        '''
        if not s or len(s) < 2:
            return len(s)

        left = 0
        best = 0
        count = {}
        max_freq = 1

        for right, char in enumerate(s):
            count[s[right]] = count.get(s[right], 0) + 1
            max_freq = max(max_freq, count[s[right]])
            
            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1
            
            best = max(best, right - left + 1)
        
        return max(best, right - left + 1)












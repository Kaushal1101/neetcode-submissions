class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        
        while left < right:
            l, r = s[left].lower(), s[right].lower()
            print(l, r)
            if not l.isalnum():
                left += 1
            elif not r.isalnum():
                right -= 1
            else:
                if l != r:
                    return False
                left += 1
                right -= 1
        return True
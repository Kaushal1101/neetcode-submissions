class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        target = Counter(s1)
        length = len(s1)

        for i, char in enumerate(s2):
            if char in target:
                window = Counter(s2[i: length + i])
                if window == target:
                    return True
        
        return False
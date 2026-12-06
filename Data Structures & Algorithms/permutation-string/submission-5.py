class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        target = Counter(s1)
        window = Counter()
        size = len(s1)

        for right, char in enumerate(s2):
            window[char] += 1

            # Remove the character that falls outside the window
            if right >= size:
                outgoing = s2[right - size]
                window[outgoing] -= 1

                if window[outgoing] == 0:
                    del window[outgoing]

            if window == target:
                return True

        return False
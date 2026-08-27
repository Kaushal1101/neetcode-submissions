class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []
        for number in range(n + 1):
            binary = bin(number)[2:]
            count = 0
            for b in binary:
                if b == "1":
                    count += 1
            ans.append(count)
        
        return ans
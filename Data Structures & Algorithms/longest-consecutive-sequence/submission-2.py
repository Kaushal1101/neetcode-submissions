class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        best = 0
        num_set = set(nums)
        for n in nums:
            if n - 1 not in num_set:
                curr = 1
                val = n
                while val + 1 in num_set:
                    curr += 1
                    val += 1

                best = max(best, curr)
        
        return best


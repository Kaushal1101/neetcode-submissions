class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        ans = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            val = nums[i]
            left, right = i + 1, len(nums) - 1

            while left < right:
                num_sum = nums[left] + nums[right]
                if num_sum < -val:
                    left += 1
                elif num_sum > -val:
                    right -= 1
                else:
                    ans.append([val, nums[left], nums[right]])
                    left += 1
                    right -= 1

                    while left < len(nums) and nums[left] == nums[left - 1]:
                        left += 1

                    while right > left and nums[right] == nums[right + 1]:
                        right -= 1
        
        return ans

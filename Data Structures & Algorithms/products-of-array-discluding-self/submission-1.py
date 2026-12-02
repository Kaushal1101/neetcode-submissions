class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod_arr = [1]
        for i in range(len(nums) - 1):
            prod_arr.append(prod_arr[-1] * nums[i])
        
        right_prod = 1
        for i in range(len(nums) - 1, -1, -1):
            prod_arr[i] *= right_prod
            right_prod *= nums[i]
            
        return prod_arr
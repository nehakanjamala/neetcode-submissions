class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1
        suffix = 1
        result = [1]*(len(nums))
        for i in range(len(nums)): #[1,2,4,6]
            result[i] = prefix
            prefix *= nums[i]
        for i in range(len(nums)-1,-1,-1):
            result[i] *= suffix
            suffix *= nums[i]
        return result
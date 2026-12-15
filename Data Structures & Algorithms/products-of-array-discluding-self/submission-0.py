class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 2, 4, 6]
        # [][][][]
        result = []
        for i in range(len(nums)): #i=0
            total = 1
            # previous indexes
            for prev in range(i):
                total *= nums[prev]
            for after in range(i+1,len(nums)):
                total *= nums[after]
            # multiply everything before with everything after
            result.append(total)
        return result
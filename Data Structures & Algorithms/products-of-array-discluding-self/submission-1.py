class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 2, 4, 6]
        # [][][][]
        result = []
        total = 1
        for i in range(len(nums)): #i=0
            total *= nums[i]
        for i in range(len(nums)):
            if total == 0 and nums[i] == 0:
                ans = 1
                for prev in range(i):
                    ans *= nums[prev]
                for after in range(i+1,len(nums)):
                    ans *= nums[after]
            else:
                ans = total//nums[i]
            result.append(ans)
        return result
        
            

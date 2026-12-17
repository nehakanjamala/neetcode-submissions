class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = set()
        # sort array
        nums.sort() # [-4, -1, -1, 0, 1, 2]
        # fix one number and use two pointers to find the other two
        for i in range(len(nums)):
            target = 0 - nums[i]
            left = i + 1
            right = len(nums) - 1
            while left < right:
                if nums[left]+nums[right] < target:
                    left +=1
                elif nums[left]+nums[right] > target:
                    right -=1
                else:
                    result.add((nums[i],nums[left],nums[right])) 
                    left += 1
                    right -= 1
        return list(result)
        
                

        
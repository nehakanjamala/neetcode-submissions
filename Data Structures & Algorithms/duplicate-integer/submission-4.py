class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nodups = set(nums)
        if len(nums) > len(nodups):
            return True
        return False
        
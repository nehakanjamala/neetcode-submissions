class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # [2,20,4,10,3,4,5]
        sorted_nums = sorted(set(nums)) # sort and remove duplicates
        # [2,3,4,5,10,20]
        i=0
        max_count = 0
        while i < len(sorted_nums): # traverse and count
            count = 1
            j = i
            while j+1 < len(sorted_nums) and sorted_nums[j+1] - sorted_nums[j] == 1:
                count += 1
                j += 1
            max_count = max(max_count,count)
            i = j+1
        return max_count

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # remove duplicates [2,20,4,10,3,4,5]
        num_set = set(nums)
        # [2,20,4,10,3,4,5]
        longest = 0
        for num in num_set:
            if num-1 not in num_set:
                count = 1
                while num+count in num_set:
                    count += 1
                longest = max(longest,count)
        return longest
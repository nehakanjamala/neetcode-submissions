from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int) # num : count
        bucket = [[] for i in range(len(nums)+1)]
        result = []
        for num in nums:
            freq[num] +=1 #calculate freq of everything
        # add to the buckets (index is count, value is num)
        for num, count in freq.items():
            bucket[count].append(num) # bucket can have multiple nums
        # traverse thru buckets, and get k most frequent
        for i in range(len(bucket)-1, 0, -1):
            # for every number in a bucket
            for num in bucket[i]:
                result.append(num)
                if len(result) == k:
                    return result


        
from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int) # num : count
        result = []
        for num in nums:
            freq[num] +=1
        for num,count in freq.items():
            if count >= k:
                result.append(num)
        return result
        
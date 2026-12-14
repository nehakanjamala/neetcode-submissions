from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int) # num : count
        bucket = [[] for i in range(len(nums)+1)] #index is freq, val is num
        result = []
        for num in nums: # ex: [1,2,2,3,3,3]
            freq[num] +=1 #calculated freq of each number
        for num, count in freq.items():
            bucket[count].append(num) #[][1][2][3][][][]
        # check for k most frequent
        for i in range(len(bucket)-1,0, -1):
            for n in bucket[i]:
                result.append(n)
                if len(result) == k:
                    return result


        
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited = {} # num: index
        for i,num in enumerate(nums):
            needed = target - num
            if needed in visited:
               return [min(visited[needed],i), max(visited[needed],i)]
            else:
                visited[num] = i


        
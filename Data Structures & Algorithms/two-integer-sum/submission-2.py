class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited = {} #num:index
        result = []
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in visited:
                result.append(min(i, visited[needed]))
                result.append(max(i, visited[needed]))
                return result
            else:
                visited[nums[i]] = i 
        
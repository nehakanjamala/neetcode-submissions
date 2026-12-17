class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0 #index
        right = len(numbers)-1 #index
        while left < right:
            # if it's too large than move the right down
            while numbers[left]+numbers[right] > target:
                right -= 1
            # if it's too small move left up
            while numbers[left]+numbers[right] < target:
                left += 1
            if numbers[left]+numbers[right] == target:
                return [left+1, right+1]
            

        
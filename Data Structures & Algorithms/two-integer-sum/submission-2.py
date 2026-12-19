class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i,x in enumerate(nums):
            find = target - x
            if find in seen:
                return [seen[find], i]
            seen[x] = i
        return -1
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        numset = set(nums)

        output = 0
        for x in nums:
            curr = x
            curr_best = 1
            if curr-1 not in numset:
                while curr not in seen: 
                    seen.add(curr)
                    if curr+1 in numset:
                        curr_best +=1
                        curr+=1
            output = max(output, curr_best)
        return output
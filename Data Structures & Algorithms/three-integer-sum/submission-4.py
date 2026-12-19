class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        output = []
        seen = set()
        for i, x in enumerate(nums):
            if i > 0 and x == nums[i-1]:
                continue

            target = -x
            j, k = i+1, len(nums)-1
            while j < len(nums)-1 and j < k:
                summ = nums[j] + nums[k]

                if summ > target:
                    k-=1
                elif summ < target:
                    j+=1
                else:
                    to_add = [x,nums[j],nums[k]]
                    if tuple(to_add) not in seen:
                        output.append(to_add)
                        seen.add(tuple(to_add))
                    j+=1
                    k-=1
        return output
                
            
            
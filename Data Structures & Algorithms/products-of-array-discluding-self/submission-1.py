class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # pre
        pre = 1

        output = []
        for x in nums:
            output.append(pre)
            pre*=x
        
        post = 1
        for i in range(len(nums)-1,-1,-1):
            x = nums[i]
            output[i]*=post
            post*=x
        return output
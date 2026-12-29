class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)

        # prefix calculation
        i = 1
        while i < len(nums):
            prefix[i] = prefix[i-1] * nums[i-1]
            i += 1

        # suffix calculation
        i = len(nums) - 2
        while i > -1:
            suffix[i] = suffix[i+1] * nums[i+1]
            i -= 1

        res = [1] * len(nums)
        i = 0
        while i < len(nums):
            res[i] = prefix[i] * suffix[i]
            i += 1
        
        return res
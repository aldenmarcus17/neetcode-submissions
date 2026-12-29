class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1] * len(nums)
        suffix = [1] * len(nums)
        res = [0] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                prefix[0] = nums[0]
            else:
                prefix[i] = prefix[i-1] * nums[i]

        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                suffix[len(nums)- 1] = nums[len(nums) - 1]
            else:
                suffix[i] = suffix[i+1] * nums[i]
    
        for i in range(1, len(nums) - 1):
            res[i] = prefix[i-1] * suffix[i+1]
        
        res[0] = suffix[1]
        res[len(nums) - 1] = prefix[len(nums) - 2]
        
        return res

            


        
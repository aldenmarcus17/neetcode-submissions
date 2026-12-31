class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        prev2, prev1 = nums[0], max(nums[0], nums[1])
        for idx in range(2, len(nums)):
            prev2, prev1 = prev1, max(prev1, prev2 + nums[idx])
        
        return max(prev1, prev2)
        
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        elif len(nums) == 2:
            return max(nums)
        
        prevA2, prevA1 = nums[0], max(nums[0], nums[1])
        prevB2, prevB1 = nums[1], max(nums[1], nums[2])

        for idx in range(3, len(nums)):
            prevA2, prevA1 = prevA1, max(prevA1, prevA2 + nums[idx - 1])
            prevB2, prevB1 = prevB1, max(prevB1, prevB2 + nums[idx])
        
        return max(prevA1, prevB1)
        
        
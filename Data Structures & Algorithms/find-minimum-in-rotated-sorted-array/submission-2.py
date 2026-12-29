class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        if l == r:
            return nums[l]

        while l <= r:
            mid = l + (r - l) // 2

            if mid != 0 and nums[mid] < nums[mid-1] or (mid == 0 and nums[0] < nums[len(nums) - 1]):
                return nums[mid]
            elif nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid - 1
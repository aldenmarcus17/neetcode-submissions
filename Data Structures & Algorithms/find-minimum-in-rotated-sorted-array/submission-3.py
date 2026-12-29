class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1
        if nums[0] <= nums[-1]:
            return nums[l]

        while l <= r:
            mid = l + (r - l) // 2

            if nums[mid] < nums[mid-1]:
                return nums[mid]
            elif nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid - 1
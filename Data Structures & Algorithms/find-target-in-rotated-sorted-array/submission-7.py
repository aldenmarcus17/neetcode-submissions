class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        # 6 1 2 3 4 5
        # 3 4 5 6 1 2 

        while l <= r:          
            mid = l + (r - l) // 2
            print(f"curr mid: {mid}. l: {l}. r: {r}")
            
            if nums[mid] == target:
                return mid

            # left side sorted
            if nums[mid] >= nums[l]:
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1

            # right side sorted
            else:
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1

        return -1
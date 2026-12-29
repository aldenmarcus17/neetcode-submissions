class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        
        for i, num in enumerate(nums):
            if num in hashmap and hashmap[num] != i:
                return [hashmap[num], i]
            hashmap[target - num] = i

            
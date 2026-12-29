class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = [0] * len(nums)
        
        for i, n in enumerate(nums):
            hashmap[i] = n
        
        for i, n in enumerate(nums):
            x = target - n
            if x in hashmap and hashmap.index(x) != i:
                return [min(i, hashmap.index(x)), max(i, hashmap.index(x))]


        
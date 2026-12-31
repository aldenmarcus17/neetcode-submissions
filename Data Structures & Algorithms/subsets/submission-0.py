class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        idx = 0
        res = [[]]

        while idx < len(nums):
            for subset in res:
                if nums[idx] not in subset:
                    cpy = subset.copy()
                    cpy.append(nums[idx])
                    res.append(cpy)
            
            idx += 1
        
        return res

        
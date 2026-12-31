class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        idx = 0
        res = [[]]

        while idx < len(nums):
            length = len(res)
            idxx = 0
            while idxx < length:
                if nums[idx] not in res[idxx]:
                    cpy = res[idxx].copy()
                    cpy.append(nums[idx])
                    res.append(cpy)
                
                idxx += 1
            
            idx += 1
        
        return res

        
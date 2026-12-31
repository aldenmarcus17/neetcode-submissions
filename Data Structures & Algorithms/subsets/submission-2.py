class Solution:
    def _dfs(self, nums, idx, path, res):
        print(idx)
        if idx >= len(nums):
            cpy = path.copy()
            res.append(cpy)
            return
        
        path.append(nums[idx])
        self._dfs(nums, idx + 1, path, res)

        path.pop()
        self._dfs(nums, idx + 1, path, res)

    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        self._dfs(nums, 0, [], res)
        return res
        
        
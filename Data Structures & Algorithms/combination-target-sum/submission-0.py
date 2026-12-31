class Solution:
    def __init__(self):
        self.target = None
        self.res = []
        self.path = []
    
    def _dfs(self, nums, idx, sumSoFar):
        if sumSoFar > self.target:
            return
        if idx >= len(nums):
            if sumSoFar == self.target:
                cpy = self.path.copy()
                self.res.append(cpy)
            return
        
        self.path.append(nums[idx])
        self._dfs(nums, idx, sumSoFar + nums[idx])

        self.path.pop()
        self._dfs(nums, idx + 1, sumSoFar)
    
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.target = target
        self._dfs(nums, 0, 0)
        return self.res
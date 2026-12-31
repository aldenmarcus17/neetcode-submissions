class Solution:
    def __init__(self):
        self.used = set()
        self.path = []
        self.res = []

    def _dfs(self, nums):
        if len(self.used) >= len(nums):
            cpy = self.path.copy()
            self.res.append(cpy)
            return
        
        for idx in range(len(nums)):
            if idx not in self.used:
                self.used.add(idx)
                self.path.append(nums[idx])
                self._dfs(nums)
                self.path.pop()
                self.used.remove(idx)

    def permute(self, nums: List[int]) -> List[List[int]]:
        self._dfs(nums)
        return self.res

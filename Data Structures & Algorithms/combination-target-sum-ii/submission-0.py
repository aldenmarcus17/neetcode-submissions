class Solution:
    def __init__(self):
        self.target = None
        self.res = []
        self.path = []

    def _dfs(self, candidates, idx, sumSoFar, prev):
        if sumSoFar > self.target:
            return
        elif idx >= len(candidates):
            if sumSoFar == self.target:
                cpy = self.path.copy()
                self.res.append(cpy)
            return

        newPrev = candidates[idx]
        self.path.append(newPrev)
        self._dfs(candidates, idx + 1, sumSoFar + newPrev, newPrev)
        self.path.pop()

        if prev != candidates[idx]:
            self._dfs(candidates, idx + 1, sumSoFar, prev)

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        cpy = sorted(candidates)
        self.target = target
        self._dfs(cpy, 0, 0, -1)
        return self.res
        
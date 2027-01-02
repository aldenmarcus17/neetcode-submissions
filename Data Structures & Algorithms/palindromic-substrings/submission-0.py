class Solution:
    def _checkSubset(self, s: str, l: int, r: int) -> int:
        num = 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
            num += 1
            l -= 1
            r += 1
        return num

    def countSubstrings(self, s: str) -> int:
        idx = 0
        total = 0
        while idx < len(s):
            total += self._checkSubset(s, idx, idx) + self._checkSubset(s, idx, idx + 1)
            idx += 1
        
        return total
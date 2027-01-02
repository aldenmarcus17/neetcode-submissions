class Solution:
    def _getBest(self, s: str, l: int, r: int) -> Tuple[int, int]:
        cand_l, cand_r = l, l
        while l >= 0 and r < len(s) and s[l] == s[r]:
            cand_l, cand_r = l, r
            l -= 1
            r += 1
        return cand_l, cand_r

    def longestPalindrome(self, s: str) -> str:
        best_l, best_r = 0, 0
        
        res = s[0]
        idx = 0
        while idx < len(s):
            for l, r in ((idx, idx), (idx, idx + 1)):
                cand_l, cand_r = self._getBest(s, l, r)
                if cand_r - cand_l > best_r - best_l:
                    best_r, best_l = cand_r, cand_l
                    res = s[best_l: best_r + 1]
            idx += 1
        
        return res
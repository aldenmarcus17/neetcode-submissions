from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        freq1 = dict(Counter(s1))
        freq2 = dict(Counter(s2[:len(s1)]))
                
        if freq1 == freq2:
            return True
        
        for r in range(len(s1), len(s2)):
            l = r - len(s1)

            freq2[s2[l]] -= 1
            if freq2[s2[l]] == 0:
                del freq2[s2[l]]
            freq2[s2[r]] = 1 + freq2.get(s2[r], 0)

            if freq1 == freq2:
                return True
        
        return False


        
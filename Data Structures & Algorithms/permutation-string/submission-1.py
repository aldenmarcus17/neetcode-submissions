class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        freq1 = {}
        for x in s1:
            freq1[x] = 1 + freq1.get(x, 0)

        freq2 = {}
        for i in range(len(s1)):
            freq2[s2[i]] = 1 + freq2.get(s2[i], 0)
                
        if freq1 == freq2:
            return True
        
        for l in range(1, len(s2) - len(s1) + 1):
            r = l + len(s1) - 1

            freq2[s2[l-1]] -= 1
            if freq2[s2[l-1]] == 0:
                del freq2[s2[l-1]]
            freq2[s2[r]] = 1 + freq2.get(s2[r], 0)

            if freq1 == freq2:
                return True
        
        return False


        
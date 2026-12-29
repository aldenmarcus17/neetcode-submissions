from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        
        countT = Counter(t)
        current = {}
        letterToI = {}

        i = 0
        for key in countT:
            letterToI[key] = i
            i += 1

        flags = [False] * len(countT)
        
        shortest = float('inf')
        shortestString = ""

        l = 0
        for r in range(len(s)): 
            if s[r] in t:
                current[s[r]] = current.get(s[r], 0) + 1
                if current[s[r]] >= countT[s[r]]:
                    flags[letterToI[s[r]]] = True
            
            while all(flags):
                if s[l] in t:
                    current[s[l]] -= 1
                    if r - l < shortest:
                        shortest = r - l
                        shortestString = s[l: r + 1]
                    if current[s[l]] < countT[s[l]]:
                        flags[letterToI[s[l]]] = False
                l += 1  
    
        return shortestString
        

                

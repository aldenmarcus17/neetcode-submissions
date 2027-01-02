class Solution:
    def numDecodings(self, s: str) -> int:
        if not s or s[0] == "0":
            return 0

        # 123456
        prev2, prev1 = 1, 1
        for idx in range(1, len(s)):
            curr = 0
            if s[idx] != "0":
                curr += prev1
            
            temp = s[idx-1: idx+1]
            if temp[0] != "0" and 10 <= int(temp) <= 26:
                curr += prev2
            
            prev2, prev1 = prev1, curr
        
        return prev1
        
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        idx = 0
        while idx < len(temperatures):
            idxTemp = temperatures[idx]
            while stack and stack[-1][0] < idxTemp:
                targetIdx = stack.pop()[1]
                res[targetIdx] = idx - targetIdx
            
            stack.append((temperatures[idx], idx))
            idx += 1
        
        return res


        
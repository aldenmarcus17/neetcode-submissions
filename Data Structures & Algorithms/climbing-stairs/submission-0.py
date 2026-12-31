class Solution:
    def climbStairs(self, n: int) -> int:
        steps = [0] * (n + 1)

        idx = 0
        while idx <= n:
            if idx == 0 or idx == 1:
                steps[idx] = 1
            else:
                steps[idx] = steps[idx-1] + steps[idx-2]
            idx += 1

        return steps[idx-1]
        
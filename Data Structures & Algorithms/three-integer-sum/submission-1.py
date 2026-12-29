class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sort = sorted(nums)
        res = []

        for i in range(len(sort) - 2):
            left, right = i + 1, len(sort) - 1

            if sort[i] > 0:
                break
            
            if i > 0 and sort[i] == sort[i-1]:
                continue

            while left < right:
                cur = sort[i] + sort[left] + sort[right]

                if cur == 0:
                    res.append([sort[i], sort[left], sort[right]])

                    while left < right and sort[left+1] == sort[left]:
                        left += 1
                    
                    while left < right and sort[right-1] == sort[right]:
                        right -= 1

                if cur >= 0:
                    right -= 1
                else:
                    left += 1
        
        return res
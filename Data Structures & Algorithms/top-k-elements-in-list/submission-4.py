class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums) + 1)]
        hashmap = {}

        for num in nums:
            if num in hashmap:
                hashmap[num] += 1
            else:
                hashmap[num] = 1
        
        for num in hashmap:
            buckets[hashmap[num]].append(num)

        res = []
        ii = 0
        for i in range(len(nums), 0, -1):
            for num in buckets[i]:
                res.append(num)
                ii += 1
                if ii >= k:
                    return res
        
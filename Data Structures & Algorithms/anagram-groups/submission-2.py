class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for word in strs:
            ordrep = [0] * 26
            for x in word:
                ordrep[ord(x) - ord('a')] += 1
            
            if tuple(ordrep) in hashmap:
                hashmap[tuple(ordrep)].append(word)
            else:
                hashmap[tuple(ordrep)] = [word]

        return list(hashmap.values())
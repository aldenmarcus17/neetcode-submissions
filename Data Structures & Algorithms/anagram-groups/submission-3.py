class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for string in strs:
            key = [0] * 26
            for letter in string:
                key[ord(letter) - ord('a')] += 1
            
            if tuple(key) in hashmap:
                hashmap[tuple(key)].append(string)
            else:
                hashmap[tuple(key)] = [string] 
        
        return list(hashmap.values())
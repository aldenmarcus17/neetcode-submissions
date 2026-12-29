class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for string in strs:
            len_str = len(string)
            encoded = encoded + str(len_str) + "#" + string
        
        print(encoded)
        return encoded


    def decode(self, s: str) -> List[str]:
        i = 0

        res = []
        while i < len(s):
            len_string_str = ""
            while s[i] != '#':
                len_string_str = len_string_str + s[i]
                i += 1
            
            length = int(len_string_str)
            i += 1

            string = s[i : i + length]
            i += length
            
            res.append(string)
        
        return res

class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""
        for x in s:
            if x.isalnum():
                cleaned += x.lower()

        ptr1 = 0
        ptr2 = len(cleaned) - 1

        while ptr1 < ptr2:
            if cleaned[ptr1] != cleaned[ptr2]:
                return False
            
            ptr1 += 1
            ptr2 -= 1

        return True

        
class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(ch for ch in s if ch.isalnum()).lower()
        n = len(cleaned)
        
        for i in range(len(cleaned)//2):
            if cleaned[i] != cleaned[-i-1]:
                return False
        
        return True

        
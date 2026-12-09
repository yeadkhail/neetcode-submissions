class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(ch for ch in s if ch.isalnum()).lower()
        # print(s)
        # if len(s)%2 != 0:
        #     return False
        
        for i in range(int(len(s)/2)):
            if s[i] != s[-(i+1)]:
                print("returning false at {}",i)
                return False
        return True
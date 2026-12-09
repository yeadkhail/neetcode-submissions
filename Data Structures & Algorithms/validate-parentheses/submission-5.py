class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        brakets = { ')' : '(' , '}' : '{' , ']': '['}


        for i in s:
            if i not in brakets:
                stack.append(i)
            
            else:
                if not stack or stack[-1] != brakets[i]:
                    return False
                stack.pop()

            
        return not stack
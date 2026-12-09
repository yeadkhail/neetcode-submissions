class Solution:
    def checkValidString(self, s: str) -> bool:
        

        from functools import lru_cache
        @lru_cache(None)
        def dfs(i,open):
            if open < 0:
                return False
            if i == len(s):
                return open == 0
            result = False

            if s[i] == '(':
                open += 1
                return dfs(i+1, open)
            elif s[i] == ')':
                if open > 0:
                    open -= 1
                    return dfs(i+1,open)
                else:
                    return False
            else:
                
                result = result or dfs(i+1,open+1)
                if open > 0:
                    result = result or dfs(i+1,open-1)
                result = result or dfs(i+1, open)
            return result
                

        return dfs(0,0)
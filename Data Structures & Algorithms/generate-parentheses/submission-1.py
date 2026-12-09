class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        
        def dfs(open: int ,close: int ,string: str):
            if open == n and close == n:
                res.append(string)
                return
            
            if open  < n :
                dfs(open+1,close,string + "(")

            if close < open:
                dfs(open,close+1,string+ ")")

        dfs(0,0,"")
        return res

            
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row, col = len(board),len(board[0])
        path = set()


        def dfs(i,j,count) -> bool:
            if count == len(word):
                return True
            if i < 0 or j < 0 or i >= row or j >= col or word[count] != board[i][j] or (i,j) in path:
                return False
            path.add((i,j))
            directions = [(-1,0),(0,-1),(0,+1),(+1,0)]
            result = False
            for dir in directions:
                if dfs(i+dir[0],j+dir[1],count+1):
                    return True
            path.remove((i,j))
            return False
        

        for a in range(row):
            for b in range(col):
                if dfs(a,b,0):
                    return True      
        
        return False
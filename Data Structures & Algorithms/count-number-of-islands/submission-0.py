class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        l,b = len(grid), len(grid[0])
        grids = [[False for _ in range(b)] for _ in range(l)]
        def dfs(i:int,j:int):
            if grids[i][j]:
                return 
            if grid[i][j] == "1":
                grids[i][j] = True
            else:
                return

            if i+1 < l :
                dfs(i+1,j)
            if i-1 >= 0:
                dfs(i-1,j)
            if j+1 < b:
                dfs(i,j+1)
            if j-1 >= 0:
                dfs(i,j-1)
            return 
        count = 0
        for i in range(l):
            for j in range(b):
                if not grids[i][j] and grid[i][j]!= "0":
                    count+= 1
                    dfs(i,j)
        
        return count

        
        
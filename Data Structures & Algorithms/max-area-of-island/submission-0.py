class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        l,b = len(grid),len(grid[0])
        check_grid = [[False for _ in range(b)] for _ in range(l)]

        def dfs(i,j)->int:
            if check_grid[i][j]:
                return 0
            if grid[i][j] == 0:
                return 0
            check_grid[i][j] = True
            total = 1
            if i+1 < l :
                total += dfs(i+1,j)
            if i-1 >= 0:
                total += dfs(i-1,j)
            if j+1 < b:
                total += dfs(i,j+1)
            if j-1 >= 0:
                total += dfs(i,j-1)
            
            return total
        
        max_total = 0
        for i in range(l):
            for j in range(b):
                if not check_grid[i][j] and grid[i][j] :
                    max_total = max(max_total,dfs(i,j))
        
        return max_total
                
        



        
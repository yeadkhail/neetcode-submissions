class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rottens = []
        q= deque()
        time, fresh = 0,0
        rows,cols = len(grid) , len(grid[0])

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] ==1:
                    fresh += 1
                if grid[i][j] == 2:
                    q.append([i,j])
        
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        while q and fresh > 0:
            time+=1 
            for i in range(len(q)):
                r,c = q.popleft()
                for dr, dc in directions:
                    row,col = dr + r, dc+c
                    if (row < 0 or row == rows or
                        col < 0 or col == cols or 
                        grid[row][col] != 1):
                        continue
                    grid[row][col]  = 2
                    q.append([row,col])
                    fresh-=1
        return time if fresh == 0 else -1



        

        
        
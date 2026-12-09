class Solution:
    def solve(self, board: List[List[str]]) -> None:
        notbordered = set()
        visited = set()

        rows, cols = len(board),len(board[0])

        def dfs(r,c):
            directions = [[1,0],[-1,0],[0,1],[0,-1]]
            for i,j in directions:
                if (r+i < 0 or r+i == rows or c+j< 0 or c+j == cols or board[r+i][c+j]  == "X" or (r+i,c+j) in notbordered):
                    continue
                notbordered.add((r+i,c+j))
                dfs(r+i,c+j)
        for r in range(rows):
            if board[r][0] == "O":
                notbordered.add((r,0))
                visited.add((r,0))
                dfs(r,0)
            if board[r][cols-1] == "O":
                 notbordered.add((r,cols-1))
                 visited.add((r,cols-1))
                 dfs(r,cols-1)

        for c in range(cols):
            if board[0][c] == "O":
                notbordered.add((0,c))
                visited.add((0,c))
                dfs(0,c)
            if board[rows-1][c] == "O":
                 notbordered.add((rows-1,c))
                 visited.add((rows-1,c))
                 dfs(rows-1,c) 

        res = []
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in notbordered:
                    board[r][c] = "X"

        return

            

        
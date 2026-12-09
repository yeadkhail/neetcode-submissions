class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        boxes = [set() for _ in range(9)]

        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]


        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in rows[i] or board[i][j] in columns[j] or board[i][j] in boxes[int(i/3)*3 + int(j/3)]:
                    return False
                else:
                    rows[i].add(board[i][j])
                    columns[j].add(board[i][j])
                    boxes[int(i/3)*3 + int(j/3)].add(board[i][j])

        return True
        
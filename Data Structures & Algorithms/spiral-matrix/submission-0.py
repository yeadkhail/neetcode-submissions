class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        left , right = 0,len(matrix[0])
        top,bottom = 0,len(matrix)
        res = []

        while left < right and top < bottom :
            for i in range(left,right):
                res.append(matrix[top][i])
            top+= 1
            for i in range(top,bottom):
                res.append(matrix[i][right-1])
            right-= 1
            if not (left < right and top < bottom):
                break
            for i in range(left,right):
                res.append(matrix[bottom-1][right-i-1+left])
            bottom -=1
            for i in range(top, bottom):
                res.append(matrix[bottom-i-1+top][left])
            left+= 1
        
        return res
        
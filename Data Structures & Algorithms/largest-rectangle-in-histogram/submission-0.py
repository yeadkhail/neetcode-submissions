class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        maxval = 0
        stack.append((0,heights[0]))
        for i in range(1,len(heights)):
            if stack[-1][1] < heights[i]:
                stack.append((i,heights[i]))
            else:
                count = i
                while stack and stack[-1][1] >= heights[i]:
                    maxval = max(maxval,stack[-1][1]*(i-stack[-1][0]))
                    count = stack[-1][0]
                    stack.pop()

                stack.append((count,heights[i])) 
        length = len(heights)
        while stack:
            maxval = max(maxval,stack[-1][1]*(length-stack[-1][0]))
            stack.pop()

        return maxval
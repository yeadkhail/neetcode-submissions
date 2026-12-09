class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0 for i in range(len(temperatures))]
        for i in range(1,len(temperatures)):
            if temperatures[i-1] >= temperatures[i]:
                stack.append(i-1)
                print(i-1)
            else:
                result[i-1] = 1
                while stack and temperatures[i] > temperatures[stack[-1]]:
                    last = stack[-1]
                    stack.pop()
                    result[last] = i - last
        return result

        
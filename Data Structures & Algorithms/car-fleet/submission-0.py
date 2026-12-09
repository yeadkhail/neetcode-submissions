class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(position[i],speed[i]) for i in range(len(position)) ]
        cars.sort(reverse=True)
        print(cars)
        stack = []
        for i in range(len(cars)):
            time = (target - cars[i][0])/cars[i][1]
            print(time)
            if not stack:
                stack.append(time)
            elif stack[-1] >= time:
                continue
            else:
                stack.append(time)
        
        return len(stack)
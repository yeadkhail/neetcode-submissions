class Solution:
    def isHappy(self, n: int) -> bool:
        def sumofsquare(a):
            sum = 0
            while a:
                sum += pow(a % 10,2)
                a = a//10
            return sum
        hset = set()
        while n not in hset:
            hset.add(n)
            n = sumofsquare(n)
            if n == 1:
                return True
        
        return False
        
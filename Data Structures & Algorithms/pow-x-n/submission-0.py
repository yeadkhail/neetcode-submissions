class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x== 0:
            return 0
        if n == 1:
            return x
        if n == 0:
            return 1
        if n < 0:
            return 1/self.myPow(x,-n)
        
        if n%2:
            val = self.myPow(x,math.floor(n/2))
            val = val*val*x
            return val

        else:
            val = self.myPow(x,math.floor(n/2))
            return val*val
        

        
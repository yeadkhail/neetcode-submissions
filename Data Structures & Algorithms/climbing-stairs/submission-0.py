class Solution:
    def climbStairs(self, n: int) -> int:
        memo = [ -1 for i in range(n+1)]

        def climber(n):
            if memo[n] != -1:
                return memo[n]
            if n <= 0:
                return 0
            if n==1:
                return 1
            if n==2:
                return 2
            memo[n] = climber(n-1) + climber(n-2)
            return memo[n]
        
        return climber(n)

                
        
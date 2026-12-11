class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        l = len(nums)
        res = []
        substring = []
        
        def dfs(i):
            if i >= len(nums):
                res.append(substring.copy())
                return
            
            substring.append(nums[i])

            dfs(i+1)
            substring.pop()
            dfs(i+1)
            return
        
        dfs(0)
        return res
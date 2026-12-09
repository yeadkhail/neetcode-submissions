class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []
        candidates.sort()
        def dfs(i,sum,curr):
            if sum > target:
                return
            if i >= len(candidates):
                if sum == target:
                    res.append(subset.copy())
                return
            
            subset.append(candidates[i])
            dfs(i+1,sum+candidates[i],candidates[i])
            subset.pop()
            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i = i+1
            dfs(i+1,sum,candidates[i])
        
        dfs(0,0,candidates[0])
        return res
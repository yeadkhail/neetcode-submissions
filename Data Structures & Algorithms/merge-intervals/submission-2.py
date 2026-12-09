class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        curr = intervals[0]
        res = []

        for i in intervals[1:]:
            if i[0] > curr[1]:
                res.append(curr)
                curr = i
            else:
                curr = [min(curr[0],i[0]),max(curr[1],i[1])]
        
        if curr not in res:
            res.append(curr)
        return res
        

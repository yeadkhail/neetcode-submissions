class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        curr = intervals[0][1]
        cout = 0
        curr_count = 0

        for i in intervals[1:]:
            if curr <= i[0]:
                curr = i[1]
            else:   
                curr_count+= 1
            
                curr = min(curr,i[1])
        
        return curr_count
        
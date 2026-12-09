"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = [x.start for x in intervals]
        start.sort()
        end = [x.end for x in intervals] 
        end.sort()
        count = 0
        maxcount = 0
        s,e = 0,0
        while s < len(intervals):
            if start[s] < end[e]:
                s+= 1
                count += 1

            else:
                e += 1
                count -=1
            
            maxcount = max(count,maxcount)
        return maxcount
            


        
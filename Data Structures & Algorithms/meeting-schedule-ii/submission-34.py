"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        rooms = 0
        

        starts = sorted([m.start for m in intervals])
        ends = sorted([m.end for m in intervals])

        i = 0
        for start in starts:
            if i < len(ends) and ends[i] <= start:
                rooms -= 1
                i += 1
            
            rooms += 1

        return rooms

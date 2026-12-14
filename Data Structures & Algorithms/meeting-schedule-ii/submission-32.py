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
        intervals.sort(key = lambda x: x.start)
        i = 0
        ends = sorted([inter.end for inter in intervals])
        for inter in intervals:
            rooms += 1
            if ends[i] <= inter.start:
                rooms -= 1
                i += 1

        return rooms
        
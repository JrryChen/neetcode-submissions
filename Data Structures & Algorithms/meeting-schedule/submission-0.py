"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = sorted(intervals, key=lambda x: x.start)
        i = 1
        n = len(intervals)
        while i < n:
            if intervals[i - 1].end > intervals[i].start:
                return False
            i += 1
        return True    
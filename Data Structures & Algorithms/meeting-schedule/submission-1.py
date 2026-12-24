"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool: 
        ordered = sorted(intervals, key=lambda iv: iv.start)
        for prev,curr in zip(ordered, ordered[1:]):
            if prev.end>curr.start:
                return False
        return True

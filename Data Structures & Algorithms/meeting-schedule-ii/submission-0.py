"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        rooms = []
        for iv in sorted(intervals, key= lambda x:x.start):
            start,end = iv.start, iv.end
            if rooms and rooms[0]<=start:
                heapq.heapreplace(rooms,end)
            else:
                heapq.heappush(rooms,end)

        return len(rooms)
        
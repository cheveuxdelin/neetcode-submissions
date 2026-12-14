"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # let's keep track of number of concurrent meetings at a time
        # and we just gotta return the max of them

        events = []

        for interval in intervals:
            events.append((interval.start, 1))
            events.append((interval.end, -1))
        events.sort()

        current = 0
        result = 0

        for _, delta in events:
            current += delta
            result = max(result, current)
        return result
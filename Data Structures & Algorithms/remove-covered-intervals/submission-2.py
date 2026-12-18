class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        # equal intervals both stay.
        # we gotta find groups of grouped intervals really 
        # (count the times it goes from > 0 to 0)

        # events = []
        # for start, end in intervals:
        #     events.append((start, 1))
        #     events.append((end, -1))

        # result = 0

        # for _, delta in events:
        # i dont think this would work easily. but what if we sort by start time, length
        # and we go on to discard the ones that, by the natural order, we know could be inbetween

        intervals.sort(key=lambda x: (x[0], -x[1]))
        # every interval is different, so we can really track the furthest end
        furthest_end = intervals[0][1]
        result = 1

        for interval in intervals[1:]:
            if interval[1] > furthest_end:
                furthest_end = interval[1]
                result += 1
        return result
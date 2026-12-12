class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        def are_overlapping(a, b):
            return max(a[0], b[0]) < min(a[1], b[1])

        # the idea is that if we remove the bigger interval on an overlap, we give most space back.

        intervals.sort()
        current = intervals[0]
        n_removals = 0

        for i in range(1, len(intervals)):
            if are_overlapping(current, intervals[i]):
                if current[1] > intervals[i][1]:
                    current = intervals[i]
                n_removals += 1
            else:
                current = intervals[i]
        return n_removals


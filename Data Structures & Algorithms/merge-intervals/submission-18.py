class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        def are_overlapping(a, b):
            return max(a[0], b[0]) <= min(a[1], b[1])
        def merge_intervals(a, b):
            return [
                min(a[0], b[0]),
                max(a[1], b[1]),
            ]

        # we gotta sort them first in order to check overlap easiest
        intervals.sort()

        result = [intervals[0]]

        for i in range(1, len(intervals)):
            if are_overlapping(result[-1], intervals[i]):
                result[-1] = merge_intervals(
                    result[-1],
                    intervals[i]
                )
            else:
                result.append(intervals[i])
        return result
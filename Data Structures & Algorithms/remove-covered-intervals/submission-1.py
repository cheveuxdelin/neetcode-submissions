class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))

        # we just gotta check for each if they are encapsulating the subsequent ones

        max_right = intervals[0][1]
        result = 1

        for i in range(1, len(intervals)):
            if intervals[i][1] > max_right:
                result += 1
                max_right = intervals[i][1]
        return result 
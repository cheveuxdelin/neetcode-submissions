class Solution:
    def removeCoveredIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: (x[0], -x[1]))

        # we just gotta check for each if they are encapsulating the subsequent ones

        current = 0
        result = 1

        for i in range(1, len(intervals)):
            if intervals[i][1] > intervals[current][1]:
                result += 1
                current = i
        return result 
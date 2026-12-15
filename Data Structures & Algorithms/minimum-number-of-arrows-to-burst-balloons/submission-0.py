class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort()

        earliest_end = points[0][1]
        result = 0

        for point in points:
            if point[0] <= earliest_end:
                earliest_end = min(earliest_end, point[1])
            else:
                earliest_end = point[1]
                result += 1
        return result + 1
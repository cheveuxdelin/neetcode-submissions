class Solution:
    def visibleMountains(self, peaks: List[List[int]]) -> int:
        intervals = [(x-y, x+y) for x, y in peaks]
        dup = Counter(intervals)

        intervals.sort(key=lambda x: (x[0], -x[1]))

        max_right = -sys.maxsize
        result = 0

        for l, r in intervals:
            if r > max_right and dup[(l, r)] == 1:
                result += 1
            max_right = max(max_right, r)
        return result
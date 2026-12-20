import bisect

class TimeMap:

    def __init__(self):
        self.d = collections.defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        # since we know all timestamps are same, lets just use bisecT_left. they are the same
        self.d[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""

        left = 0
        right = len(self.d[key])

        while left < right:
            mid = (left + right) // 2
            if self.d[key][mid][0] > timestamp:
                right = mid
            else:
                left = mid + 1
        if left == 0:
            return ""
        return self.d[key][left-1][1]


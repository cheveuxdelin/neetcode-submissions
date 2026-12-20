import bisect

class TimeMap:

    def __init__(self):
        self.d = collections.defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        # since we know all timestamps are same, lets just use bisecT_left. they are the same
        bisect.insort_left(self.d[key], (timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        # empty
        if len(self.d[key]) == 0:
            return ""

        # first element greater than timestamp. one previous is <= timestamp
        candidate = bisect.bisect_right(self.d[key], timestamp, key=lambda x: x[0])

        # all of them are too high
        if candidate == 0:
            return ""
        
        return self.d[key][candidate-1][1]
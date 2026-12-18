class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)   # closest to target first
        stack = []   # arrival time of each fleet, front to back

        # now that we sorted by position (first index means closest to target)
        # we will make a strictly increasing stack
        # because a slower car closer to target will slow any faster ones behind it

        previous = -math.inf
        n = 0

        for p, s in cars:
            time = (target - p) / s
            if time > previous:
                previous = time
                n += 1
        return n
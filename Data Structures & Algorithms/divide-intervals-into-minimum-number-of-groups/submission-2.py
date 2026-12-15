class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        events = []

        for start, end in intervals:
            events.append((start, -1, 1))
            events.append((end, 1, -1))
        events.sort()

        n_opened = 0
        max_opened = 0

        for _, _, delta in events:
            n_opened += delta
            max_opened = max(max_opened, n_opened)
        return max_opened

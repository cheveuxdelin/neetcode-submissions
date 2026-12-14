class Solution:
    def removeInterval(self, intervals: List[List[int]], toBeRemoved: List[int]) -> List[List[int]]:
        rem_start, rem_end = toBeRemoved
        result = []
        for start, end in intervals:
            if start < rem_start:
                result.append([start, min(end, rem_start)])
            if end > rem_end:
                result.append([max(start, rem_end), end])
        return result
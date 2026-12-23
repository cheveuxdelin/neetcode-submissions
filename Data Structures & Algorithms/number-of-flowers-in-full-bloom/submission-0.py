import bisect

class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        # doesnt seem as hard as it is? compute a timeline of blooming changes
        # and binary search over each people?
        # sorting both lists and having two pointers could also be a solution
        # but sorting each list sort of makes the complexity same (confirm please)

        events = []
        for flower in flowers:
            events.append((flower[0], 1))
            events.append((flower[1]+1, -1)) # we convert to half open [start_blooming, no_longer_blooming)
        events.sort()

        timelines = [(0,0)]
        for timestamp, delta in events:
            timelines.append((timestamp, timelines[-1][1]+delta))
        
        # after all that, lets find the persons arrival time corresponding
        # given arrival time t, a timestamp t+1 would be ahead of arrival time
        # it can only be a timestamp <= t 
        # also no need to safeguard for 0 since we have (0,0)
        result = []
        for query in people:
            q = bisect.bisect_right(timelines, query, key=lambda x: x[0])-1
            result.append(timelines[q][1])
        return result




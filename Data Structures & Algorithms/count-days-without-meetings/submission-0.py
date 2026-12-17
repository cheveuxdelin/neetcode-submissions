class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        # obvious solution:
        # make an array with element for each day and keep it true/false
        # scales bad

        # nice solution, convert into events array
        # sweep into them and keep track of how many events are happening at a time
        # find the gaps that are zero event times. return the number of.

        events = []
        for start, end in meetings:
            events.append((start, 1))
            events.append((end+1, -1))
        events.sort()

        previous = 1
        n_events = 0
        result = 0

        for timestamp, delta in events:
            if n_events == 0:
                result += timestamp - previous
            n_events += delta
            previous = timestamp
        result += days - previous + 1
        return result

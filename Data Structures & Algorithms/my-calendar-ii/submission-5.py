class MyCalendarTwo:
    
    def __init__(self):
        self.events = []
        

    def book(self, startTime: int, endTime: int) -> bool:
        new_events = self.events.copy()
        new_interval = [startTime, endTime]

        i = 0
        while i < len(new_events) and new_events[i][0] <= startTime:
            i += 1
        new_events.insert(i, new_interval)

        # simulate now
        end_times = []
        for interval in new_events:
            while end_times and end_times[0] <= interval[0]:
                heapq.heappop(end_times)
            heapq.heappush(end_times, interval[1])

            if len(end_times) == 3:
                return False
        
        self.events = new_events
        return True
        


# Your MyCalendarTwo object will be instantiated and called as such:
# obj = MyCalendarTwo()
# param_1 = obj.book(startTime,endTime)
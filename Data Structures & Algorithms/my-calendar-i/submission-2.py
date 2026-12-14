class MyCalendar:
    
    def __init__(self):
        self.times = []
        

    def book(self, startTime: int, endTime: int) -> bool:
        # we gonna keep them sorted by start time and that is how we will be able to maintain a structure for searching

        i = 0
        while i < len(self.times) and self.times[i][1] <= startTime:
            i += 1
        
        # if its end of list, we can just append
        # but also, we can straight up check if endTime is less than the next startTime, effectively condensing the 2 conditions in 1
        if i < len(self.times) and endTime > self.times[i][0]:
            return False
        
        self.times.insert(i, (startTime, endTime))
        return True
        


# Your MyCalendar object will be instantiated and called as such:
# obj = MyCalendar()
# param_1 = obj.book(startTime,endTime)
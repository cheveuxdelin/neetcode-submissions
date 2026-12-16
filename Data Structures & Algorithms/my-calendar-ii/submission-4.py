class MyCalendarTwo:
    
    def __init__(self):
        self.first_layer = []
        self.second_layer = []
        

    def book(self, startTime: int, endTime: int) -> bool:
        def get_intersection(a, b):
            return [max(a[0], b[0]), min(a[1], b[1])]
        def are_intersecting(a, b):
            return max(a[0], b[0]) < min(a[1], b[1])
        
        new_interval = [startTime, endTime]
        
        for interval in self.second_layer:
            if are_intersecting(interval, new_interval):
                return False
        
        for interval in self.first_layer:
            if are_intersecting(interval, new_interval):
                self.second_layer.append(get_intersection(interval, new_interval))
        
        self.first_layer.append(new_interval)
        return True
        
        


# Your MyCalendarTwo object will be instantiated and called as such:
# obj = MyCalendarTwo()
# param_1 = obj.book(startTime,endTime)
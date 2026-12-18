class MinStack:

    def __init__(self):
        self.numbers = []
        self.mins = []
        

    def push(self, val: int) -> None:
        self.numbers.append(val)
        
        if not self.mins:
            self.mins.append(val)
        else:
            self.mins.append(min(self.mins[-1], val))
        

    def pop(self) -> None:
        self.numbers.pop()
        self.mins.pop()

    def top(self) -> int:
        return self.numbers[-1]
        

    def getMin(self) -> int:
        return self.mins[-1]
        

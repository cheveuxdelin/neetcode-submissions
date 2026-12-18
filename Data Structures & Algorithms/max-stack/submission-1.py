class MaxStack:

    def __init__(self):
        self.maximums = [] # (-value, id)
        self.stack = [] # (value, id)
        self.removed = set()
        self.t = 0

    def push(self, x: int) -> None:
        self.stack.append((x, self.t))
        heapq.heappush(self.maximums, (-x, -self.t))
        self.t += 1

    def pop(self) -> int:
        self._clean_stack()
        value, id = self.stack.pop()
        self.removed.add(id)
        return value
        

    def top(self) -> int:
        self._clean_stack()
        return self.stack[-1][0]
        

    def peekMax(self) -> int:
        self._clean_heap()
        return -self.maximums[0][0]
        

    def popMax(self) -> int:
        self._clean_heap()
        neg_value, neg_id = heapq.heappop(self.maximums)
        self.removed.add(-neg_id)
        return -neg_value

    
    def _clean_stack(self):
        while self.stack[-1][1] in self.removed:
            self.stack.pop()
    def _clean_heap(self):
        while -self.maximums[0][1] in self.removed:
            heapq.heappop(self.maximums)

        


# Your MaxStack object will be instantiated and called as such:
# obj = MaxStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.peekMax()
# param_5 = obj.popMax()

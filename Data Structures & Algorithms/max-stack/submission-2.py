import heapq

class StackNode:
    def __init__(self, value: int, id: int):
        self.value = value
        self.id = id
        self.is_removed = False
    
    def __lt__(self, other: any):
        if self.value == other.value:
            return self.id > other.id
        return self.value > other.value

class MaxStack:
    def __init__(self):
        self.stack: list[StackNode] = []
        self.maxs: list[StackNode] = []
        self.t = 0
        

    def push(self, x: int) -> None:
        node = StackNode(x, self.t)
        self.stack.append(node)
        heapq.heappush(self.maxs, node)
        self.t += 1

    def pop(self) -> int:
        self._clean_stack()
        node = self.stack.pop()
        node.is_removed = True
        return node.value
        

    def top(self) -> int:
        self._clean_stack()
        return self.stack[-1].value
    
    def peekMax(self) -> int:
        self._clean_heap()
        return self.maxs[0].value

    def popMax(self) -> int:
        self._clean_heap()
        node = heapq.heappop(self.maxs)
        node.is_removed = True
        return node.value
        
    
    def _clean_stack(self):
        while self.stack[-1].is_removed:
            self.stack.pop()
    def _clean_heap(self):
        while self.maxs[0].is_removed:
            heapq.heappop(self.maxs)

class StockSpanner:

    def __init__(self):
        # [value, count]
        self.stack = []

    def next(self, price: int) -> int:
        n = 1
        while self.stack and price >= self.stack[-1][0]:
            n += self.stack.pop()[1]
        self.stack.append((price, n))
        return n


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)

# this does not seem complicated at all
# its just creating an array of how many days, a current price is bigger than
# monotonic strictly decreasing
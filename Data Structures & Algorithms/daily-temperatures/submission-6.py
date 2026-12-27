class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # we look for the next bigger temperature
        # we need a decreasing monotonic stack
        # we solve for the current one in the loop

        result = [0] * len(temperatures)
        stack = []

        # the ones inside the stack are the elements that have not found a greater elements
        # when they are found, we pop and process

        for i, t in enumerate(temperatures):
            while stack and t > temperatures[stack[-1]]:
                index = stack.pop()
                result[index] = i - index
            stack.append(i)
        return result
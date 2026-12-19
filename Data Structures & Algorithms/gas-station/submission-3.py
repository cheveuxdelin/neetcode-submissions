class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # whtas the property we want
        # first natural step would be to convert gas/cost into deltas
        # we ant to start where the delta is largest positive?
        # [5,-5,3,3]
        # no. counter example above
        # the idea is to start at where you would accumulate most.
        # to keep count of each position requires  o(n) space (?)
        # thats completely ok
        # but its o(n**2)

        deltas = [g-c for g, c in zip(gas, cost)]

        if sum(gas) < sum(cost):
            return -1

        current = -sys.maxsize
        starting_position = -sys.maxsize

        for i in range(len(deltas)):
            if deltas[i] > current + deltas[i]:
                starting_position = i
                current = deltas[i]
            else:
                current += deltas[i]
        return starting_position if current >= 0 else - 1

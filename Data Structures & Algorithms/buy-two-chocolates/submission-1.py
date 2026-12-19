class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        # minimize the sum is performed by picking the biggest and smallest number possible
        # there's an additional restriction that you need a non-negative leftover money
        # so i need to pick the lowest highest-lowest possible thats > 0

        prices.sort()
        # j = len(prices)-1

        # the proof that this is the best solution is that,
        # picking the second largest element, or the second smallest,
        # can only make the solution worse, not better

        # while money - prices[j] - prices[0] <= 0:
        #     j -= 1

        # return money - prices[j] - prices[0]

        # actually, not at all, you just have to pick the two smallest lol what

        if money - prices[0] - prices[1] >= 0:
            return money-prices[0]-prices[1] 
        return money

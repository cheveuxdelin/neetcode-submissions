import bisect

class Solution:
    def maximumBeauty(self, items: List[List[int]], queries: List[int]) -> List[int]:
        # i see no rule about whether more price equals more beauty
        # it seems logical to me but it does not get stated as a rule
        # so this needs a bit of change

        # i feel like creating an interval of ranges of for each new max price
        # whats the highest beauty we can buy so far is the rightmost solution
        items.sort()
        # [price_treshold, max_beauty]
        prices = []
        for price, beauty in items:
            if not prices or prices[-1][1] < beauty:
                prices.append([price, beauty])
            elif prices[-1][1] == beauty:
                prices[-1][0] = price
        
        # now that we have this. we can just binary search into finding the last price <= budget
        # bisect_left is first price >= budget
        # (first price index > budget+1)-1 == last price index <= budget
        result = []
        for budget in queries:
            position = bisect.bisect_left(prices, budget+1, key=lambda x: x[0])-1
            if position < 0:
                result.append(0)
            else:
                result.append(prices[position][1])
        return result




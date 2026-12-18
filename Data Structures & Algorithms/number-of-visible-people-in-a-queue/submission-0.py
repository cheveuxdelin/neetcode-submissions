class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        # for each position i, its about finding how many can they see
        # and that means how many minions are to the right
        # as a monotonic stack strictly increasing
        # you dont need a stack for this approach, you just need to count
        # for each starting index, how many are increasing
        # results = [0] * len(heights)

        # for i in range(len(heights)-1):
        #     previous = heights[i]
        #     n = 0
        #     for j in range(i+1, len(heights)):
        #         if heights[j] > previous:
        #             previous = heights[j]
        #             n += 1
        #     results[i] = n
        # return results
        # # this will not work either

        result = [0] * len(heights)

        # we need to create a strictly increasing stack for each minion no question

        for i in range(len(heights)-1):
            previous = 0
            n = 0
            for j in range(i+1, len(heights)):
                n += heights[j] > previous
                previous = max(previous, heights[j])

                if heights[j] >= heights[i]:
                    break
            result[i] = n
        return result











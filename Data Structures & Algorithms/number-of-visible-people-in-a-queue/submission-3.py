class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        # the people a person can see are the peaks standing in front of him.
        # thats the first insight im thinking on.
        # since its directional:
        # given two people a, b; in that order, if a=2 and b=1, a can see all people b can see +1
        # taking this back into a generalized thought, a person on the left can see all the people of the
        # people of the right can see that are <= this person
        # so we can keep a decreasing stack
        # the order of iteration matters. we first will compute the one to the right. he can see no one
        # dp/stack/etc
        # once a person goes into the stack, its result its actually final, so we can go ahead and put it somewhere
        # at the same time as putting him into the array

        # (height)
        stack = []
        result = [0] * len(heights)

        for i in range(len(heights) - 1, -1, -1):
            current_height = heights[i]
            n_popped = 0

            while stack and current_height >= stack[-1]:
                stack.pop()
                n_popped += 1
            
            # lets save this shi
            result[i] = n_popped + bool(stack)
            stack.append(current_height)
        return result


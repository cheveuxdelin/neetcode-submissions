class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # forced choice.
        # if counting consecutively increasing, picking the first element of the candidate group
        # allows for the only correct choice possible, and even then, there could be no solution

        # theres nothing to minimize in result since its true/false, so this is best way to describe it
        c = collections.Counter(hand)

        while c:
            min_key = min(c)
            for i in range(groupSize):
                if min_key+i not in c:
                    return False
                c[min_key+i] -= 1
                if c[min_key+i] == 0:
                    c.pop(min_key+i)
        return True

class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:

        # we always give as big as possible change back
        # why? because that leaves space for the smaller bills when needed
        # we preserve the scarce resource of smaller bills in the sense of
        # for a given amount x, we need more 5 dollar bills than 20 to reach it
        # resulting in less overall bills used.
        # any other decision strategy results in just more bills needed
        # less bills needed equals optimal solution

        tens = 0
        fives = 0

        for bill in bills:
            if bill == 5:
                fives += 1
            elif bill == 10:
                tens += 1
                if fives:
                    fives -= 1
                else:
                    return False
            else:
                if tens and fives:
                    fives -= 1
                    tens -= 1
                elif fives >= 3:
                    fives -= 3
                else:
                    return False
        return True

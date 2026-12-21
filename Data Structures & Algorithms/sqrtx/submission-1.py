class Solution:
    def mySqrt(self, x: int) -> int:
        # find the first one that overshoots.
        # the answer is one below
        left = 1
        right = x+1

        while left < right:
            mid = (left + right) // 2
            print(left, right, mid)
            if mid*mid > x:
                right = mid
            else:
                left = mid+1
        return left-1
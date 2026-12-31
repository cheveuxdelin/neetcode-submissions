class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        # i dont even need to break it down its obvious
        d = collections.defaultdict(int)
        result = 0
        i = 0

        def is_valid():
            for k in "abc":
                if d[k] == 0:
                    return False
            return True

        for j, c in enumerate(s):
            d[c] += 1

            while is_valid():
                d[s[i]] -= 1
                i += 1
            result += i
        return result

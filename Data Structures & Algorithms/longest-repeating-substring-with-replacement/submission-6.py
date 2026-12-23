class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # max length of window possible is
        # len(substring) - count_of_max_repeated_char <= k

        i = 0
        d = collections.defaultdict(int)
        longest = 0
        longest_char = ""
        result = 0

        for j, c in enumerate(s):
            d[c] += 1

            # if d[c] > d[longest_char]:
            #     longest_char = c
            #     longest = d[c]
            
            while j-i+1 - max(d.values()) > k:
                d[s[i]] -= 1
                i += 1
            result = max(result, j-i+1)
        return result
            
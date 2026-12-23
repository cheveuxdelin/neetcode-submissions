class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        char_set = set()
        result = 0
        for j, c in enumerate(s):
            while c in char_set:
                char_set.discard(s[i])
                i += 1
            char_set.add(c)
            result = max(result, j-i+1)
        return result
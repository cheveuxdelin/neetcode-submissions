class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # there's only one way to do this, by minimizing the size of the substring
        # that allows for as many substrings as possible. any other decision is non optimal
        # minimizing the substring lenght by feasibility is to make sure every char in the substring
        # has also its last index included, for feasisbility
        # proof of elimination (?)

        last_index = {}
        for i, c in enumerate(s):
            last_index[c] = i

        result = []
        target_index = last_index[s[0]]
        n = 1

        for i in range(len(s)):
            target_index = max(target_index, last_index[s[i]])
            if i == target_index:
                result.append(n)
                n = 0
            n += 1
        return result

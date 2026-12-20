class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # normalizing into the sorted value is the obvious solution to group
        # creating a tuple for the key for each position is another solution, faster.
        # thats because sorting arrays of 10000 length is worse than just doing linear passes on them to update keys

        d = collections.defaultdict(list)

        for s in strs:
            key = [0] * 26
            for c in s:
                key[ord(c)-ord("a")] += 1
            d[tuple(key)].append(s)
        return list(d.values())
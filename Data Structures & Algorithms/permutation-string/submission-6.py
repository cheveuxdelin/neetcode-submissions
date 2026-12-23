class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # quite similar to the other one
        c1 = collections.Counter(s1)
        current = {}
        i = 0
        n = 0

        for j in range(len(s2)):
            current[s2[j]] = current.get(s2[j], 0) + 1
            if s2[j] in c1 and current[s2[j]] == c1[s2[j]]:
                n += 1
            
            # we start removing to keep window size len(s1)
            # so after j >= len(s1)
            # or after j - i >= len(s1)
            if j >= len(s1):
                if s2[i] in c1 and current[s2[i]] == c1[s2[i]]:
                    n -= 1
                current[s2[i]] -= 1
                if current[s2[i]] == 0:
                    current.pop(s2[i])
                i += 1
            # after all that, a candidate is feasible
            if c1 == current:
                return True
        return False

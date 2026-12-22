import bisect
import itertools

class Solution:
    def nextClosestTime(self, time: str) -> str:
        x = time[:2] + time[3:]
        combos = ["".join(p) for p in itertools.product(sorted(set(x)), repeat=4)]
        combos = [c for c in combos if c[:2] < "24" and c[2:] < "60"]
        best = combos[bisect.bisect_right(combos, x) % len(combos)]
        return best[:2] + ":" + best[2:]
                
                    
                
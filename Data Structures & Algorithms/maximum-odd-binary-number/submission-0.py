class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        # theres only one way to satisfy the number being odd
        # the last bit always gotta be 1
        # other than that, the rule of placing is, just put them at the start
        # any other arrangement would make the value smaller
        # since the largest bits are at the left

        bits = ["0"] * len(s)
        bits[-1] = "1"
        n_ones = s.count("1")-1
        for i in range(n_ones):
            bits[i] = "1"
        return "".join(bits)

class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for s in strs:
            result.extend(str(len(s)))
            result.append("#")
            result.extend(s)
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        result = []
        number = []
        
        i = 0
        while i < len(s):
            while s[i] != "#":
                number.append(s[i])
                i += 1
            i += 1

            current = []

            for _ in range(int("".join(number))):
                current.append(s[i])
                i += 1
            
            result.append("".join(current))
            number.clear()
        return result



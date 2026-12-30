class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # for every minimum palindrome found, we partition and look for others in the same way
        # thereafter, this first minimum palindrome we found will be made into the second smallest possible palindrome
        # etc etc
        # the palindrome checking is kinda rough but whatever, it doesnt matter because
        # the complexity is overshoot by the backtracking anyways

        result = []
        current = []

        def is_palindrome(i: int, j: int) -> bool:
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True

        def helper(i: int):
            if i == len(s):
                if current:
                    current_result = []
                    for substring in current:
                        current_result.append(s[substring[0] : substring[1] + 1])
                    result.append(current_result)
            else:
                for index in range(i, len(s)):
                    if is_palindrome(i, index):
                        current.append((i, index))
                        helper(index + 1)
                        current.pop()
        helper(0)
        return result
class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        stack = []
        results = [0] * len(heights)

        for j in reversed(range(len(heights))):
            while stack and heights[stack[-1]] < heights[j]:
                stack.pop()
                results[j] += 1
            if stack:
                results[j] += 1
            stack.append(j)
        return results

            
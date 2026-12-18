class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        stack = []
        results = [0] * len(heights)

        for j in range(len(heights)):
            while stack and heights[stack[-1]] <= heights[j]:
                results[stack.pop()] += 1
            if stack:
                results[stack[-1]] += 1
            stack.append(j)
        return results
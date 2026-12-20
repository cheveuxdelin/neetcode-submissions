class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = collections.Counter(nums)

        values = [(v, k) for k, v in counter.items()]
        values.sort(reverse=True)
        return [key for v, key in values[:k]]

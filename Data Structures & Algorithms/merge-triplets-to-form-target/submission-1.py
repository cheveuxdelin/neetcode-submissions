class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # if we can recreate target from triplets
        # theres an obvious rule:
        # if we merge the triples that each value is <= target,
        # the result gotta be target, or no.
        # if its not, theres not any other answer
        # this is proof by elimination by restricting the merging into
        # the target amounts
        # plaese correct me if theres a better proof
        result = [-sys.maxsize, -sys.maxsize, -sys.maxsize]

        for triplet in triplets:
            if all(a <= b for a, b in zip(triplet, target)):
                result = [
                    max(result[0], triplet[0]),
                    max(result[1], triplet[1]),
                    max(result[2], triplet[2]),
                ]
        return result == target
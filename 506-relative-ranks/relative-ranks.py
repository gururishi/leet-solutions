class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        sorted_scores = sorted(score, reverse=True)
        ranks = {
            value: str(i + 1)
            for i, value in enumerate(sorted_scores)
        }
        for medal, rank in [
            ("Gold Medal", "1"),
            ("Silver Medal", "2"),
            ("Bronze Medal", "3")
        ]:
            if rank in ranks.values():
                value = sorted_scores[int(rank) - 1]
                ranks[value] = medal
        return [ranks[s] for s in score]
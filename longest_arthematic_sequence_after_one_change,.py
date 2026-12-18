class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        ans = clean = before = fresh = old = 0
        pp = p = nan  # two previous difs
        for a, b in pairwise(nums):
            d = b - a
            old = max(
                old + 1 if d == p else 0,  # replacement stays where it was
                fresh + 1 if 2 * d == pp + p else 0,  # pp and p were averaged, d continues them
            )
            fresh = 2 + (before if 2 * pp == p + d else 0)  # p and d are averaged now
            before, clean = clean, clean + 1 if d == p else 1
            ans = max(ans, clean + 1, fresh, old)  # clean + 1: a free difference next to a plain run
            pp, p = p, d

        return min(ans, len(nums) - 1) + 1
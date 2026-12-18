from itertools import accumulate

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pn = list(accumulate(nums, initial=0))
        pc = list(accumulate(cost, initial=0))
        total = pc[n]

        dp = [0] + [float('inf')] * n

        for r in range(1, n + 1):
            dp[r] = min(
                dp[l] + pn[r] * (pc[r] - pc[l]) + k * (total - pc[l])

                for l in range(r)
            )
            
        return dp[n]
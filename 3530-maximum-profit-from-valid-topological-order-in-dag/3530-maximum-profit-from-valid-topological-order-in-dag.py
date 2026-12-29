class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        prereq = [0] * n
        for u,v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        neg_inf = -(10**10)

        dp = [neg_inf] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == neg_inf:
                continue
            pos = mask.bit_count() + 1
            for v in range(n):
                bit = 1 << v
                if (mask & bit) == 0 and (mask & prereq[v] ) == prereq[v]:
                    nxt = mask | bit 
                    candidate = cur + score[v] * pos
                    if candidate > dp[nxt]:
                        dp[nxt] = candidate
        return dp[size - 1]
        
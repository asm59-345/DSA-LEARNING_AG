class Solution:
    def maxStarSum(self, vals: list[int], edges: list[list[int]], k: int) -> int:
        n = len(vals)
        best = [0] * n

        if k > 0:
            for u, v in edges:
                if vals[v] > 0:
                    best[u] += vals[v]
                if vals[u] > 0:
                    best[v] += vals[u]

        adj_vals: list[list[int]] = [[] for _ in range(n)]
        for u, v in edges:
            if vals[v] > 0:
                adj_vals[u].append(vals[v])
            if vals[u] > 0:
                adj_vals[v].append(vals[u])

        ans = vals[0]
        for i in range(n):
            if k == 0 or not adj_vals[i]:
                star_sum = vals[i]
            else:
                neighbors = adj_vals[i]
                if len(neighbors) > k:
                    neighbors.sort(reverse=True)
                    star_sum = vals[i] + sum(neighbors[:k])
                else:
                    star_sum = vals[i] + sum(neighbors)
            if star_sum > ans:
                ans = star_sum

        return ans
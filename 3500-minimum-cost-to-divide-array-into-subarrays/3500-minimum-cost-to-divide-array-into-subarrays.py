class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)

        for i in range (n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
        total_cost = pref_cost[n]

        dp = [float('inf')] * (n+1)
        dp[0] = 0

        for r in range(1, n + 1):
            for l in range(r):
                sub_cost = pref_cost[r] - pref_cost[l]
                suffix_cost = total_cost - pref_cost[l]

                current = dp[l] + pref_nums[r] * sub_cost + k * suffix_cost
                if current < dp[r]:
                    dp[r] = current

        return dp[n]
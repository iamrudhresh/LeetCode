from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        dp = [0] + [float("inf")] * n

        for l in range(n):
            base = dp[l] + k * (C[n] - C[l])
            for r in range(l + 1, n + 1):
                candidate = base + P[r] * (C[r] - C[l])
                if candidate < dp[r]:
                    dp[r] = candidate

        return dp[n]
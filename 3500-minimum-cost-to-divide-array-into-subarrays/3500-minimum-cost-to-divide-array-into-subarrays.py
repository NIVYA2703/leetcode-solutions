class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        
        # 1-based prefix sums
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            for l in range(r):
                subarray_cost = pref_nums[r] * (pref_cost[r] - pref_cost[l])
                future_k_penalty = k * (total_cost - pref_cost[l])
                dp[r] = min(dp[r], dp[l] + subarray_cost + future_k_penalty)
                
        return dp[n]
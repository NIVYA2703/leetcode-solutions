from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            l_len = left[i - 1] if i > 0 else 0
            r_len = right[i + 1] if i + 1 < n else 0

            # Extend a single neighboring run by 1
            if i > 0:
                ans = max(ans, l_len + 1)
            if i + 1 < n:
                ans = max(ans, r_len + 1)

            # Bridge left and right non-decreasing runs by replacing nums[i]
            can_bridge = (i == 0) or (i + 1 == n) or (nums[i - 1] <= nums[i + 1])
            if can_bridge:
                ans = max(ans, l_len + 1 + r_len)

        return ans
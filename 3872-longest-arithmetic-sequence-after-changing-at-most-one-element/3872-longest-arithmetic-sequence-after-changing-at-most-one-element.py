from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        end_len = [1] * n
        end_len[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                end_len[i] = end_len[i - 1] + 1
            else:
                end_len[i] = 2

        start_len = [1] * n
        start_len[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                start_len[i] = start_len[i + 1] + 1
            else:
                start_len[i] = 2

        ans = max(max(end_len), max(start_len))

        for i in range(n):
            if i > 0:
                ans = max(ans, end_len[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, start_len[i + 1] + 1)

            if 0 < i < n - 1:
                d_left = (nums[i - 1] - nums[i - 2]) if end_len[i - 1] >= 2 else None
                d_right = (nums[i + 2] - nums[i + 1]) if start_len[i + 1] >= 2 else None
                span = nums[i + 1] - nums[i - 1]

                # 1. Full left run + nums[i] + full right run
                if d_left is not None and d_right is not None and d_left == d_right:
                    if span == 2 * d_left:
                        ans = max(ans, end_len[i - 1] + 1 + start_len[i + 1])

                # 2. Single element nums[i - 1] + nums[i] + right run
                if d_right is not None and span == 2 * d_right:
                    ans = max(ans, 1 + 1 + start_len[i + 1])

                # 3. Left run + nums[i] + single element nums[i + 1]
                if d_left is not None and span == 2 * d_left:
                    ans = max(ans, end_len[i - 1] + 1 + 1)

                # 4. Neither side has an established step; form a 3-element arithmetic run
                if d_left is None and d_right is None and span % 2 == 0:
                    ans = max(ans, 3)

        return ans
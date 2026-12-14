from typing import List

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count_upright(matrix: List[List[int]]) -> int:
            m, n = len(matrix), len(matrix[0])
            # dp[c] stores the max pyramid height with apex at (r, c)
            dp = matrix[-1][:]
            total = 0

            # Traverse bottom-up from the second-to-last row
            for r in range(m - 2, -1, -1):
                new_dp = matrix[r][:]
                for c in range(1, n - 1):
                    if matrix[r][c] == 1:
                        new_dp[c] = 1 + min(dp[c - 1], dp[c], dp[c + 1])
                        total += new_dp[c] - 1
                dp = new_dp

            return total

        # Count upright pyramids + inverse pyramids (upright on flipped grid)
        return count_upright(grid) + count_upright(grid[::-1])
        
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_extremes(is_max: bool) -> int:
            stack: list[int] = []
            total = 0

            for i in range(n + 1):
                cur = float("inf") if (is_max and i == n) else (
                    float("-inf") if (not is_max and i == n) else nums[i]
                )

                while stack and (
                    (nums[stack[-1]] <= cur) if is_max else (nums[stack[-1]] >= cur)
                ):
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    total += nums[mid] * left * right

                stack.append(i)

            return total

        return sum_extremes(True) - sum_extremes(False)
        
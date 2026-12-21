from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # Expand numeric tokens on s1
            if i < n1 and s1[i].isdigit():
                val = 0
                k = i
                while k < n1 and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + val):
                        return True
                return False

            # Expand numeric tokens on s2
            if j < n2 and s2[j].isdigit():
                val = 0
                k = j
                while k < n2 and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - val):
                        return True
                return False

            # Absorb one surplus wildcard slot from the ahead side
            if diff > 0:
                return j < n2 and dfs(i, j + 1, diff - 1)
            if diff < 0:
                return i < n1 and dfs(i + 1, j, diff + 1)

            return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)
        
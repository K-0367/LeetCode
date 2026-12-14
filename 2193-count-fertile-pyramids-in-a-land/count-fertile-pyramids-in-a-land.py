class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_directed(rows_order, step):
            dp = [row[:] for row in grid]
            total = 0

            for i in rows_order:
                for j in range(n):
                    if dp[i][j] == 0:
                        continue
                    prev_i = i + step
                    if 0 <= prev_i < m:
                        left = dp[prev_i][j - 1] if j - 1 >= 0 else 0
                        mid = dp[prev_i][j]
                        right = dp[prev_i][j + 1] if j + 1 < n else 0
                        dp[i][j] = 1 + min(left, mid, right)
                    if dp[i][j] > 1:
                        total += dp[i][j] - 1

            return total

        # Upright pyramids expand downward (step = +1), scan bottom-up
        upright = count_directed(range(m - 2, -1, -1), 1)
        # Inverse pyramids expand upward (step = -1), scan top-down
        inverse = count_directed(range(1, m), -1)
        return upright + inverse

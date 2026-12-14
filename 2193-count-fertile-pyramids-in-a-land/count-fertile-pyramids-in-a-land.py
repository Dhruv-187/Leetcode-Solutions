class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_dir(rows: range) -> int:
            prev = [0] * n
            ans = 0
            for r in rows:
                curr = [0] * n
                row = grid[r]
                for c in range(n):
                    if row[c] == 1:
                        if 0 < c < n - 1:
                            curr[c] = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        else:
                            curr[c] = 1
                        if curr[c] > 1:
                            ans += curr[c] - 1
                prev = curr
            return ans

        return count_dir(range(m - 1, -1, -1)) + count_dir(range(m))
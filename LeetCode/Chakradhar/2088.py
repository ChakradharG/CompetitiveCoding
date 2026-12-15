class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        ans = 0
        row0 = [0] * (n+2)
        row1 = [0] * (n+2)
        row0i = [0] * (n+2)
        row1i = [0] * (n+2)
        for i in reversed(range(m)):
            ii = m-1-i
            for j in range(n):
                if grid[i][j] == 1:
                    row0[j+1] = min(row1[j], row1[j+1], row1[j+2]) + 1
                    ans += row0[j+1] - 1
                else:
                    row0[j+1] = 0
                if grid[ii][j] == 1:
                    row0i[j+1] = min(row1i[j], row1i[j+1], row1i[j+2]) + 1
                    ans += row0i[j+1] - 1
                else:
                    row0i[j+1] = 0
            row0, row1 = row1, row0
            row0i, row1i = row1i, row0i

        return ans


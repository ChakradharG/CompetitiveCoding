class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        prev = {}

        ans = 0
        for i, c in enumerate(s):
            if c in prev:
                j = prev[c]
                ans += (j+1) * (i - j)
            prev[c] = i

        for c, j in prev.items():
            ans += (j+1) * (n-j)

        return ans


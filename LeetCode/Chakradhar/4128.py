class ST:
    def __init__(self, a):
        n = len(a)
        self.n = n
        self.tree = [[0, 0, 0] for _ in range(2*n)]
        for i in range(n):
            self.tree[n+i] = [a[i], 1, a[i]]
        for i in reversed(range(1, n)):
            self.tree[i] = self._merge(self.tree[2*i], self.tree[2*i+1])

    def _merge(self, lst, rst):
        return [
            lst[0] + rst[0] + lst[1]*rst[2],
            lst[1] + rst[1],
            lst[2] + rst[2]
        ]

    def query(self, l, r):
        l += self.n
        r += self.n
        resl, resr = [0, 0, 0], [0, 0, 0]
        while l < r:
            if l & 1:
                resl = self._merge(resl, self.tree[l])
                l += 1
            if r & 1:
                r -= 1
                resr = self._merge(self.tree[r], resr)
            l >>= 1
            r >>= 1
        return self._merge(resl, resr)[0]

    def update(self, i, v):
        i += self.n
        self.tree[i][0] = self.tree[i][2] = v
        while (i := i >> 1) > 0:
            x = self._merge(self.tree[2*i], self.tree[2*i+1])
            if self.tree[i] == x:
                break
            self.tree[i] = x


class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        st = ST(nums)

        ans = []
        for t, *x in queries:
            if t == 1:
                i, v = x
                st.update(i, v)
            else:
                l, r = x
                ans.append(st.query(l, r+1))

        return ans


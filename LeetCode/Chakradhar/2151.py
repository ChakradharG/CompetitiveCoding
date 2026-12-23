class Solution:
    def maximumGood(self, statements: list[list[int]]) -> int:
        n = len(statements)
        ans = 0
        for mask in range(2**n):
            valid = True
            cnt = 0
            for i in range(n):
                if ((mask >> i) & 1) == 0: # i is bad
                    continue
                cnt += 1
                for j in range(n):
                    if statements[i][j] == 2: # no statement by i on j
                        continue
                    if statements[i][j] != ((mask >> j) & 1): # statement by i on j not consistent with current mask
                        valid = False
                        break
                if not valid:
                    break
            if valid:
                ans = max(ans, cnt)

        return ans


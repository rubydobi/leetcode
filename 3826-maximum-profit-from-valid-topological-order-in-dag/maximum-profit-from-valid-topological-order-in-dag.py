class Solution:
    def maxProfit(self, n, edges, score):
        if not edges:
            return sum(s * pos for pos, s in enumerate(sorted(score), 1))

        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0

        for done in range(1 << n):
            if dp[done] != -1:
                pos = done.bit_count() + 1
                for node in range(n):
                    if not (done >> node) & 1 and (done & need[node]) == need[node]:
                        nxt = done | (1 << node)
                        dp[nxt] = max(dp[nxt], dp[done] + score[node] * pos)

        return dp[-1]

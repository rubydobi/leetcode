class Solution:
    def maxProfit(self, n, edges, score):
        if not edges:
            return sum(s * pos for pos, s in enumerate(sorted(score), 1))

        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0
        layer = [0]

        for pos in range(1, n + 1):
            next_layer = []
            for done in layer:
                for node in range(n):
                    if not (done >> node) & 1 and (done & need[node]) == need[node]:
                        nxt = done | (1 << node)
                        if dp[nxt] == -1:
                            next_layer.append(nxt)
                        dp[nxt] = max(dp[nxt], dp[done] + score[node] * pos)
            layer = next_layer

        return dp[-1]

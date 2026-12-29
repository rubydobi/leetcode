class Solution:
    def maxProfit(self, n, edges, score):
        if not edges:
            return sum(s * pos for pos, s in enumerate(sorted(score), 1))

        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        # Precompute (1 << node) and (score[node] * pos) so we don't recalculate inside the loop
        bits = [1 << i for i in range(n)]
        dp = [-1] * (1 << n)
        dp[0] = 0
        layer = [0]

        for pos in range(1, n + 1):
            next_layer = []
            gain = [s * pos for s in score]
            for done in layer:
                base = dp[done]
                for node in range(n):
                    b = bits[node]
                    if not (done & b) and (done & need[node]) == need[node]:
                        nxt = done | b
                        if dp[nxt] == -1:
                            next_layer.append(nxt)
                        val = base + gain[node]
                        if val > dp[nxt]:
                            dp[nxt] = val
            layer = next_layer

        return dp[-1]

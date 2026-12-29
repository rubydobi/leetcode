class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(s * pos for pos, s in enumerate(sorted(score), 1))

        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u

        layer = {0: 0}

        for pos in range(1, n + 1):
            next_layer = {}
            for done, total in layer.items():
                for node in range(n):
                    if not (done >> node) & 1 and (done & need[node]) == need[node]:
                        nxt = done | (1 << node)
                        next_layer[nxt] = max(next_layer.get(nxt, 0), total + score[node] * pos)
            layer = next_layer

        return max(layer.values())


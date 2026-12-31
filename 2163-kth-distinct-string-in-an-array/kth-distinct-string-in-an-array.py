class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq=Counter(arr)
        a = []
        for i in freq:
            if freq[i] == 1:
                a.append(i)
        return a[k - 1] if k <= len(a) else ""


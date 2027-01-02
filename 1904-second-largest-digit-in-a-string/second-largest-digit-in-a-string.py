class Solution:
    def secondHighest(self, s: str) -> int:
        a=-1
        b=-1
        for i in s:
            if i.isdigit():
                n=int(i)
                if (n>a):
                    b=a
                    a=n
                elif a>n>b:
                    b=n
                else:
                    continue

        return b
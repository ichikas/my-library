# https://github.com/ichikas/my-library


class FenwickTree:
    def __init__(self, n):
        self.n = n
        self.a = [0] * (n + 1)

    def add(self, p, x):
        p += 1
        a = self.a
        while p <= self.n:
            a[p] += x
            p += p & -p

    def sum(self, l, r):
        a = self.a
        sl = 0
        while l > 0:
            sl += a[l]
            l -= l & -l
        sr = 0
        while r > 0:
            sr += a[r]
            r -= r & -r
        return sr - sl

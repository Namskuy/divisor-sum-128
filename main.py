import os
from math import gcd

P = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def prime(n):
    for p in P:
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in P:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        x = y = 2
        g = 1
        while g == 1:
            x = (x * x + c) % n
            for _ in range(2):
                y = (y * y + c) % n
            g = gcd(abs(x - y), n)
        if g < n:
            return g
        c += 1


def factor(n, out):
    if n == 1:
        return
    if prime(n):
        out.append(n)
        return
    d = rho(n)
    factor(d, out)
    factor(n // d, out)


def sigma(n):
    f = []
    factor(n, f)
    s = 1
    for p in sorted(set(f)):
        s *= (p ** (f.count(p) + 1) - 1) // (p - 1)
    return s


def main():
    d = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    name = os.listdir(d)[0]
    with open(os.path.join(d, name), "rb") as f:
        data = f.read().split()
    lines = [str(sigma(int(x))) for x in data[1:1 + int(data[0])]]
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(lines) + "\n")


main()

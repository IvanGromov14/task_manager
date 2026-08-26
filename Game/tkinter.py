import sys

def main():
    n = int(sys.stdin.read().strip())
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            count = 0
            while n % d == 0:
                count += 1
                n //= d
            if count > 1:
                factors.append(f"{d}^{count}")
            else:
                factors.append(str(d))
        d += 1
    if n > 1:
        factors.append(str(n))
    print("*".join(factors))

main()

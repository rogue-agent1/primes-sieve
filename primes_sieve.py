#!/usr/bin/env python3
"""primes_sieve - Prime sieve and factorization."""
import sys, argparse, json, math

def sieve(n):
    if n < 2: return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(math.sqrt(n)) + 1):
        if is_prime[i]:
            for j in range(i*i, n+1, i): is_prime[j] = False
    return [i for i in range(n+1) if is_prime[i]]

def factorize(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d); n //= d
        d += 1
    if n > 1: factors.append(n)
    return factors

def is_prime(n):
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i+2) == 0: return False
        i += 6
    return True

def main():
    p = argparse.ArgumentParser(description="Primes toolkit")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("sieve"); s.add_argument("n", type=int)
    f = sub.add_parser("factor"); f.add_argument("n", type=int)
    c = sub.add_parser("check"); c.add_argument("numbers", nargs="+", type=int)
    args = p.parse_args()
    if args.cmd == "sieve":
        primes = sieve(args.n)
        print(json.dumps({"limit": args.n, "count": len(primes), "primes": primes if len(primes) <= 100 else primes[:50] + ["..."] + primes[-10:]}))
    elif args.cmd == "factor":
        f = factorize(args.n)
        print(json.dumps({"n": args.n, "factors": f, "is_prime": len(f) == 1}))
    elif args.cmd == "check":
        results = {str(n): is_prime(n) for n in args.numbers}
        print(json.dumps({"results": results}))
    else: p.print_help()

if __name__ == "__main__": main()

#!/usr/bin/env python3
"""Large prime generator using Miller-Rabin primality testing (stdlib-only)."""

from __future__ import annotations

import argparse
import secrets


_SMALL_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)


def is_probable_prime(n: int, rounds: int = 40) -> bool:
    if n < 2:
        return False
    for p in _SMALL_PRIMES:
        if n == p:
            return True
        if n % p == 0:
            return False
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def generate_prime(bits: int = 128) -> int:
    if bits < 8:
        raise ValueError("bits must be >= 8")
    while True:
        candidate = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if is_probable_prime(candidate):
            return candidate


def next_prime(n: int) -> int:
    if n < 2:
        return 2
    candidate = n + 1 if n % 2 == 0 else n + 2
    while not is_probable_prime(candidate):
        candidate += 2
    return candidate


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate large probable primes.")
    parser.add_argument("--bits", type=int, default=128, help="Bit length (default: 128)")
    parser.add_argument("--count", type=int, default=1, help="Number of primes (default: 1)")
    parser.add_argument("--check", type=int, default=None, help="Check if integer is probable prime")
    args = parser.parse_args()

    if args.check is not None:
        print(int(is_probable_prime(args.check)))
        return 0
    for _ in range(args.count):
        print(generate_prime(args.bits))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

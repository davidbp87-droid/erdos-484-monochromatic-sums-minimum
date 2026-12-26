#!/usr/bin/env python3
"""Adversarial check for #484: brute-force m_2(N) for N<=22 by enumerating
all 2-colourings (c_1 fixed), compare with results/table.csv; recount
witnesses; negative controls."""
import csv, itertools, sys

def count_mono(N, col):
    # col[1..N-1]; sums s=3..N, pairs a<b, a+b=s (summands in {1..N}, a!=b)
    cnt = 0
    for s in range(3, N + 1):
        if any(col[a] == col[s - a] for a in range(1, s) if a < s - a <= N - 1):
            cnt += 1
    return cnt

def brute(N):
    best, wit = 10**9, None
    for bits in itertools.product([0, 1], repeat=N - 2):
        col = [0, 0] + list(bits)  # col[1]=0 by symmetry; index by vertex
        # col list: col[0] unused, col[1]=0, col[2..N-1]=bits
        v = count_mono(N, col)
        if v < best:
            best, wit = v, col
    return best, wit

def main():
    rows = {int(r["N"]): r for r in csv.DictReader(open("results/table.csv"))}
    for N in range(3, 23):
        b, _ = brute(N)
        assert b == int(rows[N]["m2"]), (N, b, rows[N])
        if N >= 7:
            assert b == N // 2 - 1, (N, b)
        else:
            assert b == {3: 0, 4: 0, 5: 1, 6: 1}[N], (N, b)
    # witness recount for every row
    for N, r in rows.items():
        w = r["witness"]
        assert len(w) == N - 1
        col = [0] + [int(ch) for ch in w]
        assert count_mono(N, col) == int(r["m2"]), N
    # negative controls: parity witness mutated at one vertex must not
    # recount to the claimed optimum for N=20 (flip vertex 2)
    N = 20
    col = [0] + [i & 1 for i in range(1, N)]
    assert count_mono(N, col) == 9
    col[2] ^= 1
    assert count_mono(N, col) != 9, count_mono(N, col)
    # all-one-colour control: every sum 3..N representable
    col = [0] * N
    assert count_mono(N, col) == N - 2
    print("PASS adversarial brute N<=22, witness recounts, negative controls")

if __name__ == "__main__":
    main()

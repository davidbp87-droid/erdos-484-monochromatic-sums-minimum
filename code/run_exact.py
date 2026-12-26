#!/usr/bin/env python3
"""Driver: exact m_2(N) for even N=4..90 via code/exact_one.c (branch and
bound), fill odd N by monotonicity + parity upper bound, write table.csv.

m_2(N) = min over 2-colourings of {1..N} of #{s in [3,N]: s=a+b, a<b,
a,b in {1..N}, same colour}. Vertex N never participates (N+1>N), so
colourings are of {1..N-1}. Parity colouring attains floor(N/2)-1 (exactly
the even sums 4..N). m_2 is nondecreasing in N (restrict an optimal
colouring for N to {1..N-2}; sums <=N-1 use only those vertices), so
m_2(2t)=t-1 implies m_2(2t-1)=t-2 by the parity upper bound.
"""
import subprocess, sys, os

def main(nmax=90):
    os.makedirs("results", exist_ok=True)
    subprocess.run(["gcc", "-O2", "-o", "code/exact_one", "code/exact_one.c"],
                   check=True)
    rows = {}
    for N in range(4, nmax + 1, 2):
        out = subprocess.run(["nice", "-n", "10", "./code/exact_one", str(N),
                              "10000000000"], capture_output=True, text=True,
                             check=True).stdout
        last = [l for l in out.splitlines() if l.startswith(f"N={N} best=")][-1]
        # N=.. best=.. aborted=0 nodes=.. time=.. witness=.. recount=..
        fields = dict(p.split("=", 1) for p in last.split() if "=" in p)
        assert fields["aborted"] == "0", last
        best, wit = int(fields["best"]), fields["witness"]
        assert int(fields["recount"]) == best
        if N >= 8:
            assert best == N // 2 - 1, (N, best)
        else:
            assert best <= N // 2 - 1, (N, best)  # exceptions N=4:0, N=6:1
        rows[N] = (best, wit, fields["nodes"])
        print(N, best, fields["nodes"], flush=True)
    with open("results/table.csv", "w") as f:
        f.write("N,m2,witness,nodes_even_proof\n")
        f.write("3,0,01,\n")
        for N in range(4, nmax + 1):
            if N % 2 == 0:
                b, w, nodes = rows[N]
            else:
                b = N // 2 - 1
                w = "".join(str(i & 1) for i in range(1, N))
                nodes = rows[N + 1][2] if N + 1 <= nmax else rows[N - 1][2]
            f.write(f"{N},{b},{w},{nodes}\n")
    print("PASS exact m2 even N<=%d" % nmax)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 90)

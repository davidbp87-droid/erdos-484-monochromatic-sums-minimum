# Erdős #484 — exact minimum monochromatic sums for 2 colours, N ≤ 90 (PARTIAL)

## Problem

Roth's conjecture, solved by Erdős–Sárközy–Sós [ESS89]: there is an absolute
c>0 such that any k-colouring of {1,…,N} (N large depending on k) has at
least cN integers in {1,…,N} representable as a+b with a≠b of the same
colour. ESS89 prove at least N/2 − O(N^{1−1/2^{k+1}}) *even* such integers;
for k=2, N/2 − O(log N) even ones, and the O(log N) is best possible for the
even count (a 2-colouring in which no power of 2 is a monochromatic sum).

## Prior work (declared)

Not untouched; not a solution of #484 (already solved by ESS89; Aristotle
Lean formalisation April 2026). This package computes exact finite values
of the *total* (even + odd) count for k=2, which ESS89's even-count bound
does not determine. Novelty searches 2026-12-26: erdosproblemaday page for
#484 lists no reader submission; no December-2026 Zenodo/DataCite claim
for #484 located; OEIS description search located no sequence for this
minimum (nearest hit A394445 is a different Rado-type quantity), so no
matching b-file/Links to check. "Not located" is not a priority proof.

## Claim (exact, finite, PARTIAL)

Let m₂(N) = minimum, over 2-colourings of {1,…,N}, of the number of
s ∈ {3,…,N} representable as a+b with a<b, a,b ∈ {1,…,N}, same colour
(s=1,2 are never representable; vertex N never participates).

**m₂(N) = ⌊N/2⌋ − 1 for all 7 ≤ N ≤ 90**, attained by the parity colouring
(which represents exactly the even sums). Small exceptions: m₂(3)=m₂(4)=0,
m₂(5)=m₂(6)=1. Full table with witnesses in `results/table.csv`.

So in this range no 2-colouring beats parity on the total count, even
though colourings exist that miss Ω(log N) even sums (they pay with odd
sums). Whether m₂(N) = ⌊N/2⌋−1 for all larger N is **not** claimed.

## Method and verification

- `code/exact_one.c`: branch and bound over colours of 1..N−1 (c₁=0 by
  symmetry). Lower bound = number of sums already forced representable by
  assigned same-colour pairs; prune when ≥ best (parity + local search).
  Exhaustion proves optimality. Run for every even N=4..90
  (`code/run_exact.py`); odd N follows by monotonicity of m₂ plus the
  parity upper bound (see driver docstring), with N=5,7 also brute-forced.
  Largest case N=90: ~6.7×10⁷ search nodes. The exactness of the lower
  bound is solver-trusted (this program is the proof), as declared.
- `code/adversarial.py`: independent brute force over all 2-colourings for
  N≤22 agrees; every table witness recounted independently; negative
  controls (mutated parity witness at N=20 does not recount to 9;
  all-one-colour gives N−2).
- Clean-copy rerun: `./run.sh` — PASS.

## Rerun

```
./run.sh        # exact even N<=90 (minutes), then adversarial check
```

## Disclosure

Produced with AI assistance: Muse (Meta) Spark 1.3, authorised by
David Balsa, who has not personally checked the computation. Not peer
reviewed. Intended repository: `erdos-484-monochromatic-sums-minimum`
under github.com/davidbp87-droid.

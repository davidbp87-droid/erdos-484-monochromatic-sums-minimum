Subject: Erdős #484 PARTIAL — exact m_2(N)=floor(N/2)-1 for 7≤N≤90 (2-colour monochromatic sums)

Claim (PARTIAL, finite): m_2(N), the minimum over 2-colourings of {1..N}
of #{s≤N: s=a+b, a<b same colour}, equals floor(N/2)-1 for all 7≤N≤90,
attained by parity colouring; exceptions m_2(3)=m_2(4)=0, m_2(5)=m_2(6)=1.
Table + witnesses in repo. No claim for N>90.

Prior work declared: #484 solved by Erdős–Sárközy–Sós 1989 (even-count
bound N/2-O(log N) for k=2, sharp for evens); Aristotle Lean formalisation
Apr 2026. Novelty checks 2026-12-26: no erdosproblemaday submission for
#484 located; no December-2026 Zenodo/DataCite claim located; OEIS
description search located no matching sequence (no b-file/Links to
check). Not a priority proof.

Method: branch-and-bound exact search (forced-sum lower bound, c_1=0
symmetry) for even N≤90, odd N by monotonicity + parity bound;
solver-trusted lower bound declared. Adversarial brute force N≤22 agrees,
witnesses recounted, negative controls included. Rerun: ./run.sh

Intended repo: https://github.com/davidbp87-droid/erdos-484-monochromatic-sums-minimum
Publish consent: yes

Signed: David Balsa <davidbp87@gmail.com>
AI disclosure: produced by Muse (Meta) Spark 1.3, authorised by David
Balsa, who has not personally checked it. Not peer reviewed.

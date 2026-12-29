<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Preregistration V2 repair — frozen before audit_v2 code

V1 break kept forever: C14 white jitter sigma=1.0 fidelity 0.580/0.574 vs
bar <0.40. Lesson: unit white jitter only partly decoheres a 60-oscillator
house; the honest repair tests the jitter spectrum, not a moved bar.
Fresh disjoint seeds C=2026122903, D=2026122904.

- R1 white jitter sigma=2.0 fidelity < 0.40
- R2 correlated jitter, mean tracked and removed, fidelity > 0.85
- R3 specialist house alignment under correlated tracked jitter > 0.90
- R4 generalist equal budget under same jitter still < 0.30 alignment

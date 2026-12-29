<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->

# Specialist Membrane Federation

Five small houses, each really good at one thing, connected by doors that
only open when identity AND consent both say yes. A big generalist house
with the same total size cannot be all five at once: forced to one rhythm,
it loses every house's identity. The specialists keep theirs, route work
to the right house, share what is common, and survive one house going dark.

Classical toy simulation only. Domain labels (finance, cyber, culture,
health, physical) are proxies. No NVIDIA, partnership, superintelligence,
finance, cybersecurity, health, or physical-world claim. Zero external
replication.

## Results (preregistered, fresh disjoint seeds, breaks kept)

- V1 sets A/B: **19/20 + 19/20**. Break kept: C14 white jitter sigma=1.0
  fidelity 0.580/0.574 vs bar <0.40 — unit white jitter only partly
  decoheres a house.
- V2 repair sets C/D: **4/4 + 4/4** (jitter spectrum: sigma=2.0 white
  fidelity 0.078/0.170; correlated tracked 0.995/0.997).
- Tests 5/5. Run: `python3 run_all.py`

## Laws measured

- Specialist alignment 1.000 vs generalist equal-budget ~0.000.
- Euclid routing accuracy 1.000; cross-domain transfer 0.955/0.927.
- Dual identity+consent gate attack delta exactly 0.0; metric never gates;
  consent expiry offline delta 0.0.
- Order is not meaning: R=1.000, wrong-reference alignment -1.000.
- Diversity preserved (pairwise house cosine -0.25); forced sync identity ~0.
- Competition winner share >0.999; calibration RMSE 3-way < 2-way < 1-way
  (0.030 < 0.035 < 0.843).
- Dropout one house: federation fidelity 0.987/0.996 vs monolith outage 0.
- Byzantine 25%: median alignment 1.000, mean magnitude 0.500 (damage measure).
- Energy utility argmax interior: 5 specialists of 1..10.
- Blind observer ensemble |corr| 0.074/0.121, aware 1.000; gated fragment
  leak 0.0.

## Honest limits

Toy oscillator/vector proxies, hand-set targets and utility curve; the
generalist baseline is one rhythm for five references by construction.
Next falsifiable step: learned routing under distribution shift and unequal
house sizes, external replication. Breaks kept forever in PREREG.md.

Built with Muse. From Fredericton, disability-led. No one left behind.

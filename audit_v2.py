# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""V2 repair audit: jitter spectrum. V1 C14 break stands."""
import numpy as np
from specialist import TARGETS, kuramoto, align


def audit_v2(seed):
    rng = np.random.default_rng(seed)
    out = {}
    white = rng.normal(0, 2.0, 60)
    fid_w = float(abs(np.mean(np.exp(1j * white))))
    out["R1"] = (fid_w, fid_w < 0.40)
    corr_j = rng.normal(0, 2.0) + rng.normal(0, 0.1, 60)
    fid_c = float(abs(np.mean(np.exp(1j * (corr_j - corr_j.mean())))))
    out["R2"] = (fid_c, fid_c > 0.85)
    th_s, tgt_s = kuramoto(rng, TARGETS, k=0.2)
    jit = rng.normal(0, 1.0) + rng.normal(0, 0.1, 60)
    tracked = th_s + jit - jit.mean()
    a_spec = align(tracked, tgt_s)
    out["R3"] = (a_spec, a_spec > 0.90)
    th_g, _ = kuramoto(rng, float(np.angle(np.mean(np.exp(1j * TARGETS)))), k=2.0)
    a_gen = align(th_g + jit - jit.mean(), tgt_s)
    out["R4"] = (a_gen, a_gen < 0.30)
    return out


if __name__ == "__main__":
    for name, seed in [("C", 2026122903), ("D", 2026122904)]:
        r = audit_v2(seed)
        print(f"Set {name} seed={seed}: {sum(ok for _, ok in r.values())}/{len(r)}")
        for k, (v, ok) in r.items():
            print(f"  {k}: {'PASS' if ok else 'FAIL'} {v}")

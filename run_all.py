# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Run V1 audit, V2 repair audit, and tests."""
from specialist import audit
from audit_v2 import audit_v2

if __name__ == "__main__":
    for name, seed in [("A", 2026122901), ("B", 2026122902)]:
        r = audit(seed)
        print(f"V1 set {name}: {sum(ok for _, ok in r.values())}/{len(r)}")
        for k in sorted(r, key=lambda s: int(s[1:])):
            if not r[k][1]:
                print(f"  {k} FAIL kept: {r[k][0]}")
    for name, seed in [("C", 2026122903), ("D", 2026122904)]:
        r = audit_v2(seed)
        print(f"V2 set {name}: {sum(ok for _, ok in r.values())}/{len(r)}")
    import test_specialist as t
    tests = [getattr(t, n) for n in dir(t) if n.startswith("test_")]
    for fn in tests:
        fn()
    print(f"tests: {len(tests)}/{len(tests)} PASS")

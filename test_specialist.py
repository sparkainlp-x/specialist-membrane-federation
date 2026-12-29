# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from specialist import audit, gate
from audit_v2 import audit_v2


def test_gate_metric_never_gates():
    assert gate(True, True, 0.0) is True
    assert gate(True, False, 999.0) is False
    assert gate(False, True, 999.0) is False


def test_specialist_beats_generalist_equal_budget():
    r = audit(2026122901)
    assert r["C1"][1] and r["C2"][1]


def test_order_is_not_meaning():
    assert audit(2026122902)["C8"][1]


def test_routing_and_transfer():
    r = audit(2026122901)
    assert r["C3"][1] and r["C4"][1]


def test_repair_jitter_spectrum():
    r = audit_v2(2026122903)
    assert all(ok for _, ok in r.values())

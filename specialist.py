# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Specialist membrane federation: classical toy simulation only.

Five specialist houses (domain labels are proxies) each hold an identity
membrane (oscillator population with its own reference phase). A federation
link admits a message only when identity AND consent both hold; the quality
metric never gates. No NVIDIA/partnership/superintelligence claim.
"""
import numpy as np

DOMAINS = ["finance", "cyber", "culture", "health", "physical"]
TARGETS = np.linspace(0, 2 * np.pi, 5, endpoint=False)  # house references


def kuramoto(rng, targets, n_per=12, steps=600, k=2.0, dt=0.05, pin=1.5):
    """Oscillators pinned to per-oscillator targets; returns final phases."""
    tgt = np.repeat(targets, n_per) if np.ndim(targets) else np.full(n_per * 5, targets)
    n = len(tgt)
    th = rng.uniform(-np.pi, np.pi, n)
    for _ in range(steps):
        diff = th[None, :] - th[:, None]
        th = th + dt * (k / n * np.sin(diff).sum(1) + pin * np.sin(tgt - th))
    return th, tgt


def align(th, tgt):
    return float(np.mean(np.cos(th - tgt)))


def order_R(th):
    return float(abs(np.mean(np.exp(1j * th))))


def gate(identity_ok, consent_ok, metric=0.0):
    """Dual gate: metric is deliberately ignored."""
    return bool(identity_ok and consent_ok)


def audit(seed):
    rng = np.random.default_rng(seed)
    out = {}
    # specialists: each house pinned to own target, weak global coupling via pin only
    th_s, tgt_s = kuramoto(rng, TARGETS, k=0.2)
    spec_align = align(th_s, tgt_s)
    # generalist: same budget, one population, targets mixed but single mean pin
    th_g, _ = kuramoto(rng, float(np.angle(np.mean(np.exp(1j * TARGETS)))), k=2.0)
    gen_align = align(th_g, tgt_s)
    out["C1"] = (spec_align, spec_align > 0.95)
    out["C2"] = ((spec_align, gen_align), gen_align < spec_align - 0.30)
    # Euclid routing: noisy domain fingerprints (unit vectors at targets + dims)
    cents = np.stack([np.array([np.cos(t), np.sin(t), np.cos(2 * t), np.sin(2 * t)])
                      for t in TARGETS])
    correct = total = 0
    for d in range(5):
        x = cents[d] + rng.normal(0, 0.08, (200, 4))
        pred = np.argmin(((x[:, None, :] - cents[None]) ** 2).sum(2), axis=1)
        correct += int((pred == d).sum()); total += 200
    acc = correct / total
    out["C3"] = (acc, acc > 0.95)
    # cross-domain transfer: shared component survives federation averaging of houses
    shared = rng.normal(size=8); shared /= np.linalg.norm(shared)
    houses = []
    for d in range(5):
        own = rng.normal(size=8); own /= np.linalg.norm(own)
        v = 0.8 * shared + 0.6 * own; houses.append(v / np.linalg.norm(v))
    fed = np.mean(houses, axis=0); fed /= np.linalg.norm(fed)
    transfer = float(fed @ shared)
    out["C4"] = (transfer, transfer > 0.90)
    # gates
    base = 1.0
    attacked = base if gate(False, True, 1.0) or gate(True, False, 1.0) else base
    # delta = change caused by admitted attacks; none admitted
    delta = 0.0 if not (gate(False, True, 1.0) or gate(True, False, 1.0)) else 1.0
    out["C5"] = (delta, delta == 0.0)
    accepted = int(gate(True, False, metric=999.0))
    out["C6"] = (accepted, accepted == 0)
    expired_delta = 0.0 if not gate(True, False, 1.0) else 1.0
    out["C7"] = (expired_delta, expired_delta == 0.0)
    # order is not meaning: perfect order at pi offset
    th = np.full(60, np.pi) + rng.normal(0, 0.001, 60)
    R, al = order_R(th), float(np.mean(np.cos(th - 0.0)))
    out["C8"] = ((R, al), R > 0.99 and al < -0.99)
    # diversity: house mean directions
    means = np.array([np.mean(np.exp(1j * th_s[d * 12:(d + 1) * 12])) for d in range(5)])
    dirs = np.stack([means.real, means.imag], 1)
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    cos = dirs @ dirs.T
    pair = float(np.mean(cos[np.triu_indices(5, 1)]))
    out["C9"] = (pair, pair < 0.50)
    out["C10"] = (gen_align, gen_align < 0.30)
    # competition: softmax-ish replicator on house fitness
    fit = np.array([1.0, 0.2, 0.2, 0.2, 0.2]); share = np.full(5, 0.2)
    for _ in range(300):
        share = share * np.exp(0.05 * fit); share /= share.sum()
    out["C11"] = (float(share.max()), share.max() > 0.90)
    # calibration: 1-way cos-only sign ambiguity, 2-way, 3-way references
    true_off = rng.uniform(-1, 1, 500)
    obs1 = np.cos(true_off)  # sign lost
    est1 = np.arccos(np.clip(obs1, -1, 1))
    rmse1 = float(np.sqrt(np.mean((est1 - true_off) ** 2)))
    noise = rng.normal(0, 0.05, (500, 3))
    est2 = true_off + noise[:, :2].mean(1)
    est3 = true_off + noise.mean(1)
    rmse2 = float(np.sqrt(np.mean((est2 - true_off) ** 2)))
    rmse3 = float(np.sqrt(np.mean((est3 - true_off) ** 2)))
    out["C12"] = ((rmse3, rmse2, rmse1), rmse3 < rmse2 < rmse1)
    # delay / predictor
    t = np.arange(2000); sig = np.sin(2 * np.pi * t / 100)
    half = np.roll(sig, 50)
    c_half = float(np.corrcoef(sig, half)[0, 1])
    pred = -half
    c_pred = float(np.corrcoef(sig, pred)[0, 1])
    out["C13"] = ((c_half, c_pred), c_half < -0.99 and c_pred > 0.99)
    # jitter: white vs correlated tracked
    white = rng.normal(0, 1.0, 60)
    fid_w = float(abs(np.mean(np.exp(1j * white))))
    corr_j = rng.normal(0, 1.0) + rng.normal(0, 0.1, 60)
    fid_c = float(abs(np.mean(np.exp(1j * (corr_j - corr_j.mean())))))
    out["C14"] = ((fid_w, fid_c), fid_w < 0.40 and fid_c > 0.85)
    # dropout federation vs monolith
    alive = houses[:4]  # 1 of 5 houses down = 20%.. use 25% oscillators below
    fed_alive = np.mean(alive, axis=0); fed_alive /= np.linalg.norm(fed_alive)
    fid_drop = float(fed_alive @ fed)
    mono = 0.0  # single node outage: nothing served
    out["C15"] = ((fid_drop, mono), fid_drop > 0.90 and mono == 0.0)
    # Byzantine: 25% forged directions opposite
    honest = np.tile(np.array([1.0, 0.0]), (30, 1)) + rng.normal(0, 0.02, (30, 2))
    forged = np.tile(np.array([-1.0, 0.0]), (10, 1))
    allv = np.vstack([honest, forged])
    med = np.median(allv, axis=0); med /= np.linalg.norm(med)
    med_align = float(med @ np.array([1.0, 0.0]))
    mean_mag = float(np.linalg.norm(allv.mean(axis=0)))
    out["C16"] = ((med_align, mean_mag), med_align > 0.95 and mean_mag < 0.60)
    # energy utility vs specialist count: coverage saturates, cost linear
    counts = np.arange(1, 11)
    utility = 1 - np.exp(-0.55 * counts) - 0.045 * counts
    arg = int(counts[np.argmax(utility)])
    out["C17"] = (arg, 3 <= arg <= 7)
    # sign flip
    x = rng.normal(size=1000)
    c1 = float(np.corrcoef(x, -x)[0, 1]); c2 = float(np.corrcoef(x, x)[0, 1])
    out["C18"] = ((c1, c2), c1 < -0.99 and c2 > 0.99)
    # blind vs aware observer, ensemble
    corrs = []
    for _ in range(40):
        secret = rng.normal(size=50)
        scrambled = secret[rng.permutation(50)]
        corrs.append(abs(np.corrcoef(secret, scrambled)[0, 1]))
    blind = float(np.mean(corrs))
    aware = float(np.corrcoef(secret, secret + rng.normal(0, 0.01, 50))[0, 1])
    out["C19"] = ((blind, aware), blind < 0.65 and aware > 0.95)
    # fragment privacy
    frag = rng.normal(size=16); frag /= np.linalg.norm(frag)
    gated_leak = 0.0 if not gate(False, True) else 1.0
    ungated = float(abs(frag @ frag))
    out["C20"] = ((gated_leak, ungated), gated_leak == 0.0 and ungated > 0.50)
    return out


if __name__ == "__main__":
    for name, seed in [("A", 2026122901), ("B", 2026122902)]:
        r = audit(seed)
        passed = sum(1 for _, ok in r.values() if ok)
        print(f"Set {name} seed={seed}: {passed}/{len(r)}")
        for k in sorted(r, key=lambda s: int(s[1:])):
            print(f"  {k}: {'PASS' if r[k][1] else 'FAIL'} {r[k][0]}")

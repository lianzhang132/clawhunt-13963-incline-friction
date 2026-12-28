#!/usr/bin/env python3
"""Recompute the physics for inputs/expected.csv and check every value."""
import csv, math, pathlib, sys

path = pathlib.Path(__file__).parent / "inputs" / "expected.csv"
ok = True
for row in csv.DictReader(path.open()):
    deg, mus, muk = float(row["deg"]), float(row["mus"]), float(row["muk"])
    m, g = float(row["m"]), float(row["g"])
    th = math.radians(deg)
    N = m * g * math.cos(th)
    sliding = math.tan(th) > mus
    f = muk * N if sliding else m * g * math.sin(th)
    a = g * (math.sin(th) - muk * math.cos(th)) if sliding else 0.0
    checks = {
        "state": ("sliding" if sliding else "static") == row["state"],
        "critical_deg": abs(math.degrees(math.atan(mus)) - float(row["critical_deg"])) < 0.01,
        "normal_N": abs(N - float(row["normal_N"])) < 0.01,
        "friction_N": abs(f - float(row["friction_N"])) < 0.01,
        "accel_m_s2": abs(a - float(row["accel_m_s2"])) < 0.01,
    }
    bad = [k for k, v in checks.items() if not v]
    print(row["case"], "PASS" if not bad else f"FAIL {bad}")
    ok = ok and not bad
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)

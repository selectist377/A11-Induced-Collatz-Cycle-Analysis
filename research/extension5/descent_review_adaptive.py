#!/usr/bin/env python3
"""Third finite audit, without importing either adaptive program; stdlib 3.9+."""
import argparse
import hashlib
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Exact review requires assertions; python -O is unsupported")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path,
                        default=Path(__file__).with_name("adaptive_results_v2.json"))
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("descent_review_adaptive_results.json"))
    args = parser.parse_args()
    data = json.loads(args.certificate.read_text(encoding="utf-8"))
    summaries = []
    for record, triple in zip(data["families"], ((27, 32, 7), (27, 32, 6), (6561, 8192, 2016))):
        A, b, J = triple
        rows = {row["p"]: row for row in record["endpoints"]}
        seen = []
        pairs = 0
        exceptions = []
        for p in range(2, 2048):
            ap, bp = A**p, b**p
            lo, hi = 0, p
            assert bp > ap and bp*2**hi < ap*3**hi
            while lo+1 < hi:
                mid = (lo+hi)//2
                if bp*2**mid > ap*3**mid:
                    lo = mid
                else:
                    hi = mid
            t = lo
            if t == 0:
                assert p not in rows
                continue
            seen.append(p)
            pairs += t
            row = rows[p]
            assert row["tmax"] == t
            Delta = bp*2**t-ap*3**t
            R = J*A*(3**t-2**t)
            assert Delta > 0 and bp*2**(t+1) < ap*3**(t+1)
            if Delta <= R:
                assert t == 1 and R % Delta
                exceptions.append([p, t, Delta, R, R % Delta])
            assert row["magnitude_exclusion"] == (Delta > R)
        assert seen == sorted(rows)
        assert pairs == record["admissible_pairs_covered"]
        summaries.append({"A": A, "b": b, "J": J, "endpoints": len(seen),
                          "pairs": pairs, "exceptions": exceptions})
    assert len(data["families"]) == 3
    assert sum(x["endpoints"] for x in summaries) == 6136
    assert sum(x["pairs"] for x in summaries) == 2901324
    p0 = 2048
    h0 = Fraction(307, 25)
    margin = 3*p0-Fraction(107, 10)-28*h0*h0
    slope = 56*h0/p0
    assert margin == Fraction(2388681, 1250) and margin > 0
    assert slope == Fraction(2149, 6400) and slope < 3
    unsolved = []
    for m in range(2, 362):
        solvable = any((1805*y-570) % m == 0 for y in range(m))
        assert solvable == (570 % gcd(m, 1805) == 0)
        if not solvable:
            unsolved.append(m)
    assert unsolved == [361]
    output = args.output.resolve()
    assert output.parent == Path(__file__).resolve().parent
    assert output.name.startswith("descent_")
    result = {"status": "PASS", "scope": "Finite endpoints and prime-power witness; analytic tail is reviewed in descent_review_adaptive.md",
              "certificate_sha256": hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "families": summaries, "endpoint_total": 6136, "pairs_covered": 2901324,
              "tail_endpoint_margin": str(margin), "tail_derivative_upper": str(slope),
              "primepower_moduli_checked": 360, "only_unsolved_modulus": 361}
    with output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(json.dumps({"status": "PASS", "endpoints": 6136, "pairs": 2901324,
                      "output": str(output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

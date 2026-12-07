#!/usr/bin/env python3
"""Exact, bounded certificate for three one-exception A11 word families.
Python 3.9+; standard library only; never enumerates starting integers.
The analytic theorem and finite-domain justification are in adaptive_proof_note.md.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Exact certificate checks require assertions; python -O is unsupported")

P0 = 2048
FAMILIES = ((0, 1, (2, 2)), (1, 2, (3,)), (2, 6, (2, 5)))


def block(ell, bridge):
    H = s = 0
    for k in bridge:
        H = 3 * H + ((1 << (k - 1)) - 1) * (1 << s)
        s += k
    Q = ell + len(bridge)
    D = ell + s
    return {"ell": ell, "bridge": list(bridge), "H": H,
            "Q": Q, "D": D, "A": 3 ** Q, "b": 1 << D,
            "J": (1 << (ell - 1)) * H}


def int_digest(n):
    assert n >= 0
    return hashlib.sha256(n.to_bytes(max(1, (n.bit_length()+7)//8), "big")).hexdigest()


def endpoint_digest(p, t, Delta, R):
    text = "%d:%d:%s:%s\n" % (p, t, int_digest(Delta), int_digest(R))
    return hashlib.sha256(text.encode("ascii")).hexdigest()


def finite_family(a, ell, bridge):
    data = block(ell, bridge)
    A, b, J = (data[k] for k in ("A", "b", "J"))
    assert A < b and 2*b < 3*A
    ap = bp = 1
    t = 0
    rows = []
    minimum = None
    minimum_at = None
    exceptions = []
    admissible_words = 0
    for p in range(1, P0):
        ap *= A
        bp *= b
        while bp * (1 << (t+1)) > ap * 3 ** (t+1):
            t += 1
        assert 0 <= t < p
        assert bp * (1 << t) > ap * 3 ** t
        assert bp * (1 << (t+1)) < ap * 3 ** (t+1)
        if p < 2 or t == 0:
            continue
        Delta = bp * (1 << t) - ap * 3 ** t
        R = J * A * (3 ** t - (1 << t))
        ratio = Fraction(Delta, R)
        if minimum is None or ratio < minimum:
            minimum, minimum_at = ratio, [p, t]
        if Delta <= R:
            assert t == 1, "A nontrivial endpoint failure needs new coverage"
            assert R % Delta != 0
            exceptions.append({"p": p, "t": t, "Delta": Delta,
                               "R": R, "R_mod_Delta": R % Delta})
        admissible_words += t
        rows.append({"p": p, "tmax": t, "Delta_bits": Delta.bit_length(),
                     "R_bits": R.bit_length(), "magnitude_exclusion": Delta > R,
                     "digest": endpoint_digest(p, t, Delta, R)})
    assert minimum is not None
    data.update({"a": a, "endpoints": rows, "endpoint_count": len(rows),
                 "admissible_pairs_covered": admissible_words,
                 "exceptions": exceptions, "minimum_ratio_at": minimum_at,
                 "minimum_Delta_over_R": [minimum.numerator, minimum.denominator]})
    return data


def tail_certificate():
    # log(36*2048) < 17*log(2) < 119/10.
    h = Fraction(307, 25)
    endpoint_left = 3*P0 - Fraction(107, 10)
    endpoint_right = 28*h*h
    derivative_upper = 56*h/P0
    assert 36*P0 < 2**17
    assert endpoint_left > endpoint_right
    assert derivative_upper < 3
    assert 2016 < 2**11
    return {"p0": P0, "Q_upper_coefficient": 9,
            "logJ_upper": [77, 10], "logA_lower": 3,
            "h_endpoint_upper": [h.numerator, h.denominator],
            "endpoint_margin_lower": [(endpoint_left-endpoint_right).numerator,
                                       (endpoint_left-endpoint_right).denominator],
            "derivative_upper": [derivative_upper.numerator, derivative_upper.denominator],
            "Laurent_input": "log(delta)>-28*max(log(4Q)+19/50,10)^2; D<3Q"}


def squarefree_counterexample():
    data = block(2, (2, 4, 3))
    Delta = data["b"] - data["A"]
    W = data["J"]
    assert Delta == 5*19**2 == 1805 and W == 570
    assert W % (5*19) == 0 and W % Delta != 0
    detecting = [m for m in range(2, 362) if W % gcd(m, Delta)]
    assert detecting == [361]
    return {"block": data, "ordinary_exponents": [1, 1, 2, 4, 3],
            "Delta": Delta, "W": W, "gcd": gcd(Delta, W),
            "reduced_denominator": Delta//gcd(Delta, W),
            "factorization": [[5, 1], [19, 2]], "smallest_detecting_modulus": 361}


def repetition_example():
    A, b, J, r = 27, 32, 7, 5
    Delta = b**r-A**r
    S = Delta//(b-A)
    W = J*S
    assert Delta == (b-A)*S and Delta//gcd(Delta, W) == 5
    assert Delta % 25 == 0 and Delta % 125 != 0 and W % 5 == 0 and W % 25 != 0
    return {"A": A, "b": b, "J": J, "repetition": r,
            "Delta": Delta, "W": W, "common_geometric_factor": S,
            "reduced_denominator": 5}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("adaptive_results_v2.json"))
    args = parser.parse_args()
    families = [finite_family(*f) for f in FAMILIES]
    result = {"status": "PASS", "schema": "a11-one-exception-v1",
              "scope": "X^(p-1)Y_t, p>=2, t>=1, Delta>0; only the three listed fixed bridges/baselines",
              "p0": P0, "finite_endpoint_count": sum(f["endpoint_count"] for f in families),
              "families": families, "tail": tail_certificate(),
              "squarefree_counterexample": squarefree_counterexample(),
              "repetition_example": repetition_example(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    assert result["finite_endpoint_count"] == 6136
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(json.dumps({"status": "PASS", "endpoint_count": 6136,
                      "exceptions": [f["exceptions"] for f in families],
                      "output": str(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

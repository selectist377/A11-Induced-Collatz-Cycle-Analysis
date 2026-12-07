#!/usr/bin/env python3
"""Independent checker: does not import the certificate generator.
Derives block offsets from ordinary odd steps, locates maximal t by binary
search, checks every finite endpoint, and replays 18 full rational words.
Python 3.9+, standard library only.
"""
import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

if not __debug__:
    raise RuntimeError("Exact certificate checks require assertions; python -O is unsupported")

FAMILIES = ((0, 1, (2, 2)), (1, 2, (3,)), (2, 6, (2, 5)))
P0 = 2048


def v(n, prime):
    assert n > 0
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def ordinary_data(exponents):
    C = 0
    D = 0
    for e in exponents:
        C = 3*C + (1 << D)
        D += e
    Q = len(exponents)
    A, b = 3**Q, 1 << D
    assert (b-A+C) % 4 == 0
    return A, b, (b-A+C)//4, C, D, Q


def digest_integer(n):
    return hashlib.sha256(n.to_bytes(max(1, (n.bit_length()+7)//8), "big")).hexdigest()


def digest_row(p, t, Delta, R):
    raw = "%d:%d:%s:%s\n" % (p, t, digest_integer(Delta), digest_integer(R))
    return hashlib.sha256(raw.encode("ascii")).hexdigest()


def max_t(A, b, p):
    # No logs and no monotone continuation from the previous p.
    ap, bp = pow(A, p), pow(b, p)
    lo, hi = 0, p
    assert bp > ap and bp*2**hi < ap*3**hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if bp*2**mid > ap*3**mid:
            lo = mid
        else:
            hi = mid
    assert bp*2**lo > ap*3**lo and bp*2**hi < ap*3**hi
    return lo, ap, bp


def check_row(row, A, b, J):
    p = row["p"]
    t, ap, bp = max_t(A, b, p)
    assert t == row["tmax"] and t > 0
    Delta = bp*2**t-ap*3**t
    AY, bY, JY = A*3**t, b*2**t, J*2**t
    R = J*(AY-bY)+(b-A)*JY
    assert R == J*A*(3**t-2**t) and R > 0
    assert row["Delta_bits"] == Delta.bit_length()
    assert row["R_bits"] == R.bit_length()
    assert row["digest"] == digest_row(p, t, Delta, R)
    assert row["magnitude_exclusion"] == (Delta > R)
    if Delta <= R:
        assert t == 1 and R % Delta != 0
    return t, Delta, R


def check_family(record, expected):
    a, ell, bridge = expected
    A, b, J, unused_C, D, Q = ordinary_data((1,)*ell+bridge)
    assert [record[k] for k in ("a", "ell", "bridge", "A", "b", "J", "D", "Q")] == [a, ell, list(bridge), A, b, J, D, Q]
    expected_ps = []
    for p in range(2, P0):
        if pow(b, p)*2 > pow(A, p)*3:
            expected_ps.append(p)
    assert [row["p"] for row in record["endpoints"]] == expected_ps
    assert record["endpoint_count"] == len(expected_ps)
    covered = 0
    ratios = []
    exceptions = []
    for row in record["endpoints"]:
        t, Delta, R = check_row(row, A, b, J)
        covered += t
        ratios.append((Fraction(Delta, R), [row["p"], t]))
        if Delta <= R:
            exceptions.append({"p": row["p"], "t": t, "Delta": Delta,
                               "R": R, "R_mod_Delta": R % Delta})
    ratio, location = min(ratios)
    assert record["minimum_Delta_over_R"] == [ratio.numerator, ratio.denominator]
    assert record["minimum_ratio_at"] == location
    assert record["exceptions"] == exceptions
    assert record["admissible_pairs_covered"] == covered
    return {"a": a, "endpoint_count": len(expected_ps), "pairs_covered": covered,
            "exceptions": exceptions}


def replay(a, ell, bridge, p):
    A, b, J, unused_C, unused_D, unused_Q = ordinary_data((1,)*ell+bridge)
    t, ap, bp = max_t(A, b, p)
    if t == 0:
        t = 1
        assert bp*2**t > ap*3**t
    exponents = list(((1,)*ell+bridge)*(p-1)+(1,)*(ell+t)+bridge)
    Ac, bc, Wc, C, D, Q = ordinary_data(exponents)
    Delta = bc-Ac
    assert Delta == bp*2**t-ap*3**t > 0
    W = (C+Delta)//4
    assert Wc == W and (b-A)*W == J*Delta+b**(p-1)*J*A*(3**t-2**t)
    numerator = C
    step = 0
    for i in range(p):
        run = ell if i < p-1 else ell+t
        assert (numerator+Delta) % 4 == 0
        yn = (numerator+Delta)//4
        assert v(yn, 3) == a and v(yn, 2) == run-1
        for e in (1,)*run+bridge:
            assert numerator > 0 and numerator % 2 == 1
            nxt, remainder = divmod(3*numerator+Delta, 1 << e)
            assert remainder == 0 and nxt % 2 == 1
            numerator = nxt
            step += 1
    assert step == Q and numerator == C
    denominator = Delta//gcd(Delta, W)
    assert denominator > 1
    return {"a": a, "p": p, "t": t, "D": D, "Q": Q,
            "denominator_bits": denominator.bit_length(), "ordinary_steps_checked": step}


def log_atanh_bounds(numerator, denominator, terms=80):
    x = Fraction(numerator-denominator, numerator+denominator)
    assert 0 < x < 1
    partial = sum((2*x**(2*j+1)/Fraction(2*j+1) for j in range(terms)), Fraction(0))
    error = 2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    return partial, partial+error


def check_tail(tail):
    l2, u2 = log_atanh_bounds(2, 1)
    l3, u3 = log_atanh_bounds(3, 1)
    assert u2 < Fraction(7, 10) and l3 > 1
    h = Fraction(307, 25)
    margin = 3*P0-Fraction(107, 10)-28*h*h
    derivative = 56*h/P0
    assert h == 17*Fraction(7, 10)+Fraction(19, 50)
    assert 36*P0 < 2**17 and margin > 0 and derivative < 3
    assert tail["p0"] == P0
    assert tail["endpoint_margin_lower"] == [margin.numerator, margin.denominator]
    assert tail["derivative_upper"] == [derivative.numerator, derivative.denominator]
    return {"log2_lt_7_over_10": True, "log3_gt_1": True,
            "endpoint_margin_lower": [margin.numerator, margin.denominator],
            "derivative_upper": [derivative.numerator, derivative.denominator]}


def determinant(matrix):
    n = len(matrix)
    total = 0
    for perm in itertools.permutations(range(n)):
        inversions = sum(perm[i] > perm[j] for i in range(n) for j in range(i+1, n))
        product = -1 if inversions % 2 else 1
        for i in range(n):
            product *= matrix[i][perm[i]]
        total += product
    return total


def check_cyclic_minors():
    specs = ((1, (2, 2)), (2, (3,)), (6, (2, 5)), (3, (3,)))
    blocks = [ordinary_data((1,)*ell+bridge) for ell, bridge in specs]
    checked = []
    for p in range(2, 5):
        matrix = [[0]*p for unused in range(p)]
        At = bt = 1
        for i, block in enumerate(blocks[:p]):
            A, b = block[:2]
            matrix[i][i] -= A
            matrix[i][(i+1)%p] += b
            At *= A
            bt *= b
        assert abs(determinant(matrix)) == abs(bt-At)
        counts = []
        for k in range(1, p):
            common = 0
            number = 0
            for rows in itertools.combinations(range(p), k):
                for cols in itertools.combinations(range(p), k):
                    minor = [[matrix[i][j] for j in cols] for i in rows]
                    common = gcd(common, determinant(minor))
                    number += 1
            assert common == 1
            counts.append(number)
        checked.append({"p": p, "minor_counts": counts, "determinant_abs": abs(bt-At)})
    return checked


def check_counterexamples(data):
    A, b, J, C, D, Q = ordinary_data((1, 1, 2, 4, 3))
    Delta = b-A
    assert (Delta, J, C) == (1805, 570, 475)
    assert Delta == 5*19**2 and gcd(Delta, J) == 95
    assert data["squarefree_counterexample"]["reduced_denominator"] == 19
    # Brute solving, not using the criterion, for every m <= 361.
    unsolved = []
    solution_counts = {}
    for m in range(2, 362):
        count = sum((Delta*y-J) % m == 0 for y in range(m))
        if not count:
            unsolved.append(m)
        if m in (5, 19, 95, 361):
            solution_counts[str(m)] = count
    assert unsolved == [361]
    A, b, J, C, D, Q = ordinary_data((1, 2, 2)*5)
    Delta = b-A
    assert Delta//gcd(Delta, J) == 5
    assert data["repetition_example"]["Delta"] == Delta
    assert data["repetition_example"]["W"] == J
    assert v(Delta, 5) == 2 and v(J, 5) == 1
    return {"moduli_brute_checked": 360, "smallest_unsolved": 361,
            "solution_counts": solution_counts, "repetition_denominator": 5}


def mutation_checks(data):
    import copy
    family = data["families"][0]
    A, b, J = (family[k] for k in ("A", "b", "J"))
    results = []
    for name in ("tmax", "digest", "Delta_bits", "magnitude_exclusion"):
        row = copy.deepcopy(family["endpoints"][0])
        if name == "digest":
            row[name] = "0"*64
        elif name == "magnitude_exclusion":
            row[name] = not row[name]
        else:
            row[name] += 1
        try:
            check_row(row, A, b, J)
        except AssertionError:
            results.append(name)
        else:
            raise AssertionError("undetected mutation: "+name)
    tail = copy.deepcopy(data["tail"])
    tail["endpoint_margin_lower"][0] += 1
    try:
        check_tail(tail)
    except AssertionError:
        results.append("tail_margin")
    else:
        raise AssertionError("undetected tail mutation")
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--certificate", type=Path, default=Path(__file__).with_name("adaptive_results_v2.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("adaptive_audit_v2.json"))
    args = parser.parse_args()
    data = json.loads(args.certificate.read_text(encoding="utf-8"))
    generator_path = Path(__file__).with_name("adaptive_one_defect.py")
    generator_sha256 = hashlib.sha256(generator_path.read_bytes()).hexdigest()
    assert data["source_sha256"] == generator_sha256, "Certificate/generator source mismatch"
    assert data["status"] == "PASS" and data["p0"] == P0 and len(data["families"]) == 3
    summary = [check_family(record, expected) for record, expected in zip(data["families"], FAMILIES)]
    assert sum(r["endpoint_count"] for r in summary) == data["finite_endpoint_count"] == 6136
    replays = []
    for a, ell, bridge in FAMILIES:
        for p in (3, 4, 5, 17, 127, 2047):
            replays.append(replay(a, ell, bridge, p))
    result = {"status": "PASS", "schema": "a11-one-exception-audit-v1",
              "finite_families": summary, "tail": check_tail(data["tail"]),
              "ordinary_replays": replays, "replay_words": len(replays),
              "replay_ordinary_steps": sum(r["ordinary_steps_checked"] for r in replays),
              "cyclic_minors": check_cyclic_minors(),
              "counterexamples": check_counterexamples(data),
              "rejected_mutations": mutation_checks(data),
              "generator_sha256": generator_sha256,
              "generator_source_hash_verified": True,
              "certificate_sha256": hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "limitations": "Analytic universal proofs are in the note; ordinary-step replay is only the 18 stated words; no integer starting-height enumeration."}
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(json.dumps({"status": "PASS", "endpoints": 6136, "ordinary_replay_words": len(replays),
                      "ordinary_steps": result["replay_ordinary_steps"],
                      "rejected_mutations": result["rejected_mutations"], "output": str(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()

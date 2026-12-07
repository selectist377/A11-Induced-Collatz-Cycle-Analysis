#!/usr/bin/env python3
"""Exact finite checks for descent_potential.md; Python >= 3.9, stdlib only.

The theorem is analytic.  This program verifies its finite witnesses and
all complete A11 returns from 3 <= u < --limit, u == 3 (mod 4).
No floating-point value decides any assertion; there is no orbit cutoff.
"""

import argparse
import ast
import hashlib
import json
import platform
from collections import Counter
from pathlib import Path


def valuation(n, prime):
    assert n > 0 and prime >= 2
    answer = 0
    while n % prime == 0:
        n //= prime
        answer += 1
    return answer


def complete_return(u):
    assert u >= 3 and u % 4 == 3
    ell = valuation(u + 1, 2) - 1
    n = u
    for _ in range(ell):
        assert valuation(3 * n + 1, 2) == 1
        n = (3 * n + 1) // 2
    assert n % 4 == 1
    bridge, H, s = [], 0, 0
    while n % 4 != 3:
        if n == 1:
            return None
        k = valuation(3 * n + 1, 2)
        assert k >= 2
        old_n = n
        n = (3 * n + 1) // (2 ** k)
        assert n < old_n
        H = 3 * H + (2 ** (k - 1) - 1) * 2 ** s
        s += k
        bridge.append(k)
    assert bridge and 0 < H < 2 ** s
    r = (u + 1) // 2 ** (ell + 1)
    a = valuation(r, 3)
    Q, D = ell + len(bridge), ell + s
    assert 2 ** D * (n + 1) == 3 ** Q * (u + 1) + 2 ** (ell + 1) * H
    return {
        "u": u, "next_u": n, "ell": ell, "r": r,
        "a": a, "h": r // 3 ** a, "bridge": bridge,
        "Q": Q, "D": D, "H": H,
    }


def is_special(row):
    return row["r"] == 1 and row["ell"] % 8 == 4


def check_return(row):
    ell, r, z1 = row["ell"], row["r"], row["next_u"] + 1
    power = 3 ** (ell + 1)
    if r > 1:
        assert r >= 3 and r % 2 == 1
        assert 2 * z1 <= power * r + 1
        branch = "odd_part_at_least_3"
    elif ell % 2 == 1:
        assert row["bridge"][0] >= 4
        assert 8 * z1 <= power + 7
        branch = "power_of_2_ell_odd"
    elif ell % 4 == 2:
        assert len(row["bridge"]) >= 2
        assert row["bridge"][0] == 2 and row["bridge"][1] >= 3
        assert 16 * z1 <= 3 * power + 15
        branch = "power_of_2_ell_2_mod_4"
    elif ell % 8 == 0:
        assert len(row["bridge"]) >= 3
        assert row["bridge"][:2] == [2, 2]
        assert 32 * z1 <= 9 * power + 37
        branch = "power_of_2_ell_0_mod_8"
    else:
        assert is_special(row)
        assert row["bridge"] == [2, 2]
        assert 8 * z1 == 3 * power + 7
        assert z1 > row["u"] + 1
        A = valuation(8 * z1, 2)
        successor_h = (8 * z1) // 2 ** A
        assert valuation(z1, 3) == 0 and successor_h >= 23
        assert successor_h % 15 in (1, 2, 4, 8)
        assert successor_h % 7 in (1, 2, 4)
        assert z1 & (z1 - 1) != 0
        return "special"

    # F(z) = (9*z**lambda + 37)/32.  Here z**lambda equals
    # 3**(ell+1) * r**lambda.  lambda > 11/7, so the following
    # integer inequalities certify the real bound without using floats.
    if r == 1:
        assert 32 * z1 <= 9 * power + 37
    else:
        assert (32 * z1 - 37) ** 7 <= 9 ** 7 * power ** 7 * r ** 11
    return branch


def check_successor(row):
    assert is_special(row)
    successor = complete_return(row["next_u"])
    if successor is None:
        return None
    assert not is_special(successor)
    assert successor["a"] == 0 and successor["r"] >= 23
    check_return(successor)
    r, ell = successor["r"], successor["ell"]
    z2 = successor["next_u"] + 1
    # lambda > 3/2, and the positive LHS can safely be squared.
    assert (64 * z2 - 37) ** 2 <= 81 * 3 ** (2 * (ell + 1)) * r ** 3
    return successor


def compact(row):
    return {key: row[key] for key in
            ("u", "next_u", "ell", "a", "h", "bridge")}


def main():
    if not __debug__:
        raise RuntimeError("Assertions are required; do not use python -O")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=1000000)
    parser.add_argument("--families", type=int, default=32)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("descent_checks_results.json"))
    args = parser.parse_args()
    assert args.limit >= 4 and args.families >= 1
    source = Path(__file__).resolve()
    output = args.output.resolve()
    assert output.parent == source.parent and output.name.startswith("descent_")
    if output.exists():
        raise FileExistsError("Preserve evidence: choose a new --output filename")
    ast.parse(source.read_text(encoding="utf-8"), feature_version=(3, 9))

    # The analytic comparison .5*3**(1-lambda) < 9/32.
    assert 3 ** 7 > 2 ** 11
    assert 3 ** 18 > 2 ** 28
    # .5/sqrt(23) < 9/64.
    assert 81 * 23 > 1024
    # The h<23 elimination uses just these exact modular facts.
    small_candidates = [h for h in range(1, 23, 2) if h % 3]
    modular_survivors = [h for h in small_candidates
                        if h % 15 in (1, 2, 4, 8) and h % 7 in (1, 2, 4)]
    assert modular_survivors == [1]
    # b_N > 25/8 for N >= 2**8; b_N > 391/125 for N >= 2**10.
    assert 2 ** 65 * 59049 ** 8 > 3 ** 41 * 59086 ** 8
    assert 2 ** 1016 * 531441 ** 125 > 3 ** 641 * 531478 ** 125

    counts = Counter()
    low_a = Counter()
    finite_special = []
    for u in range(3, args.limit, 4):
        counts["starts"] += 1
        row = complete_return(u)
        if row is None:
            counts["undefined_returns"] += 1
            continue
        counts["complete_returns"] += 1
        counts[check_return(row)] += 1
        low_a[str(row["a"])] += 1
        if is_special(row):
            successor = check_successor(row)
            counts["special_successor_complete" if successor else
                   "special_successor_undefined"] += 1
            finite_special.append(compact(row))

    special_family, nonspecial_family = [], []
    for j in range(args.families):
        ell = 4 + 8 * j
        row = complete_return(2 ** (ell + 1) - 1)
        assert row is not None and check_return(row) == "special"
        successor = check_successor(row)
        special_family.append({
            "ell": ell, "successor_h": (row["next_u"] + 1) //
            2 ** valuation(row["next_u"] + 1, 2),
            "next_complete": successor is not None,
        })
        ell = 16 + 32 * j
        row = complete_return(2 ** (ell + 1) - 1)
        assert row is not None and not is_special(row)
        check_return(row)
        assert row["bridge"] == [2, 2, 2]
        assert 32 * (row["next_u"] + 1) == 9 * 3 ** (ell + 1) + 37
        nonspecial_family.append({"ell": ell, "equality": True})

    result = {
        "status": "PASS",
        "scope": "Finite checks only; no claim of all-cycle exclusion",
        "python": platform.python_version(),
        "python_3_9_syntax": "PASS",
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "limit_exclusive": args.limit,
        "counts": dict(sorted(counts.items())),
        "input_a_distribution_complete_returns": dict(sorted(low_a.items(), key=lambda kv: int(kv[0]))),
        "finite_special_returns": finite_special,
        "small_odd_h_modular_survivors": modular_survivors,
        "h_1_exclusion": "Analytic factorization (2**(A/2)-3**((ell+2)/2))*(sum)=7",
        "rational_shift_certificates": [
            {"N_at_least": 256, "b": "25/8", "integer_comparison": "PASS"},
            {"N_at_least": 1024, "b": "391/125", "integer_comparison": "PASS"},
        ],
        "special_family": special_family,
        "nonspecial_sharp_family": nonspecial_family,
        "theorem_proof": "descent_potential.md",
        "orbit_cutoff": None,
    }
    with output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps({"status": "PASS", "output": str(output),
                      "counts": result["counts"],
                      "family_checks": 2 * args.families}, ensure_ascii=False))


if __name__ == "__main__":
    main()

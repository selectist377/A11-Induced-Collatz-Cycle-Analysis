#!/usr/bin/env python3
"""Read-only independent cross-check of the sibling descent evidence.
Never imports or writes descent_*; all new outputs use adaptive_*.
Python 3.9+; standard library only.
"""
import ast
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

if not __debug__:
    raise RuntimeError("This exact review requires assertions")


def v2(n):
    assert n > 0
    return (n & -n).bit_length()-1


def ordinary_step(n):
    numerator = 3*n+1
    exponent = v2(numerator)
    return numerator >> exponent, exponent


def return_data(u):
    assert u >= 3 and u % 4 == 3
    n = u
    ascent = 0
    while n % 4 == 3:
        n, exponent = ordinary_step(n)
        assert exponent == 1
        ascent += 1
    assert ascent == v2(u+1)-1
    bridge = []
    while n != 1 and n % 4 != 3:
        prev = n
        n, exponent = ordinary_step(n)
        assert exponent >= 2 and n < prev
        bridge.append(exponent)
    if n == 1:
        return None
    assert bridge
    r = (u+1) >> (ascent+1)
    z1 = n+1
    if r > 1:
        branch = "odd_part_at_least_3"
        assert 2*z1 <= 3**(ascent+1)*r+1
        assert (32*z1-37)**7 <= 9**7*3**(7*(ascent+1))*r**11
    elif ascent % 2:
        branch = "power_of_2_ell_odd"
        assert bridge[0] >= 4 and 8*z1 <= 3**(ascent+1)+7
    elif ascent % 4 == 2:
        branch = "power_of_2_ell_2_mod_4"
        assert bridge[:1] == [2] and len(bridge) >= 2 and bridge[1] >= 3
        assert 16*z1 <= 3**(ascent+2)+15
    elif ascent % 8 == 0:
        branch = "power_of_2_ell_0_mod_8"
        assert len(bridge) >= 3 and bridge[:2] == [2, 2]
        assert 32*z1 <= 9*3**(ascent+1)+37
    else:
        branch = "special"
        assert r == 1 and ascent % 8 == 4 and bridge == [2, 2]
        assert 8*z1 == 3**(ascent+2)+7 and z1 > u+1
        assert z1 % 3 and (z1 >> v2(z1)) >= 23
    return n, ascent, r, bridge, branch


def check_special_family(ell):
    data = return_data(2**(ell+1)-1)
    assert data and data[-1] == "special"
    successor_u = data[0]
    z1 = successor_u+1
    h = z1 >> v2(z1)
    assert h % 3 and h >= 23
    nxt = return_data(successor_u)
    if nxt is not None:
        u2, ell2, r2 = nxt[:3]
        assert r2 >= 23 and nxt[-1] != "special"
        assert (64*(u2+1)-37)**2 <= 81*3**(2*(ell2+1))*r2**3
    return {"ell": ell, "successor_h": h, "next_complete": nxt is not None}


def recurrence_weight_check():
    # Exact formal coefficient propagation for arbitrary memory vectors,
    # evaluated at independent rational lambda values rather than true logs.
    checked = 0
    for lam in (Fraction(3, 2), Fraction(8, 5), Fraction(5, 3)):
        d = 2-lam
        c = (lam-1)**2
        assert lam*d-1 == -c
        for p in range(1, 17):
            for j in range(p):
                memories = [int(i == j) for i in range(p)]
                values = [Fraction(0)]
                for i in range(p-1):
                    values.append(lam*values[-1]-c*memories[i])
                weight = sum(lam**k for k in range(p-1-j))
                assert sum(values) == -c*weight
                checked += 1
    return checked


def main():
    root = Path(__file__).resolve().parent
    note = root/"descent_potential.md"
    source = root/"descent_checks.py"
    evidence_path = root/"descent_checks_results.json"
    evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    assert source_hash == evidence["source_sha256"]
    ast.parse(source.read_text(encoding="utf-8"), feature_version=(3, 9))
    counts = Counter()
    for u in range(3, evidence["limit_exclusive"], 4):
        counts["starts"] += 1
        data = return_data(u)
        if data is None:
            counts["undefined_returns"] += 1
            continue
        counts["complete_returns"] += 1
        counts[data[-1]] += 1
        if data[-1] == "special":
            key = "special_successor_complete" if return_data(data[0]) else "special_successor_undefined"
            counts[key] += 1
    assert dict(counts) == evidence["counts"]
    specials = [check_special_family(row["ell"]) for row in evidence["special_family"]]
    assert specials == evidence["special_family"]
    for row in evidence["nonspecial_sharp_family"]:
        ell = row["ell"]
        data = return_data(2**(ell+1)-1)
        assert data and data[3] == [2, 2, 2]
        assert 32*(data[0]+1) == 9*3**(ell+1)+37
    survivors = [h for h in range(1, 23, 2) if h % 3 and h % 15 in (1, 2, 4, 8) and h % 7 in (1, 2, 4)]
    assert survivors == [1]
    assert 2**65*59049**8 > 3**41*59086**8
    assert 2**1016*531441**125 > 3**641*531478**125
    assert 3**7 > 2**11 and 3**18 > 2**28 and 81*23 > 1024
    result = {"status": "PASS", "source_hash_verified": True,
              "source_sha256": source_hash,
              "proof_sha256": hashlib.sha256(note.read_bytes()).hexdigest(),
              "evidence_sha256": hashlib.sha256(evidence_path.read_bytes()).hexdigest(),
              "independent_source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "finite_counts_reproduced": dict(sorted(counts.items())),
              "special_families_reproduced": len(specials),
              "nonspecial_sharp_families_reproduced": len(evidence["nonspecial_sharp_family"]),
              "modular_survivors": survivors,
              "rational_shift_comparisons": "PASS",
              "formal_recurrence_weight_cases": recurrence_weight_check(),
              "limits": "Finite arithmetic check only; universal symbolic proof was reviewed separately. No integer cycle or complete new height certificate is claimed."}
    output = root/"adaptive_review_descent_results.json"
    with output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write("\n")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()

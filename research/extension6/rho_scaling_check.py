#!/usr/bin/env python3
"""Exact-rational audit of the three joint-height rho thresholds.

Python >= 3.9, standard library only; no binary floats or numerical logarithms.
Default: deterministically write rho_scaling_check.json beside this program.
--check: regenerate in memory and compare with that saved JSON, without writing.

The finite checks instantiate the proofs in rho_scaling_note.md.  They do not
rerun the verified-height computations or prove unrestricted integer closure.
Publication adaptation: only the adapted note is a pinned live input; old
manuscript hashes are historical provenance, not mutable-source requirements.
"""

import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
INPUT_HASHES = {
    "research/extension6/rho_scaling_note.md":
        "d3e609be97ba140aaf60399c5a99de03bee17096c1aee272df2ceab76cdc0f51",
}
HISTORICAL_SOURCE_HASHES = {
    "paper/main_en.tex":
        "1db5a693c498377c1eed8e94088bcf6ac74be85b0baefede8131a74e5d852e7b",
    "README.md":
        "d2421df8a85fa4b142223482fe22ee543acb41505acce7e7d1d1797b04f560df",
}
ROWS = (
    {"a": 0, "b": F(1, 2), "t": 1, "C": F(2), "T": 7,
     "bridge": (2,), "small_count": 63, "eligible_count": 63,
     "first_noncontracting_ell": 1},
    {"a": 1, "b": F(3, 4), "t": 2, "C": F(3, 2), "T": 6,
     "bridge": (3,), "small_count": 31, "eligible_count": 10,
     "first_noncontracting_ell": 3},
    {"a": 2, "b": F(63, 64), "t": 5, "C": F(9, 8), "T": 6,
     "bridge": (2, 5), "small_count": 31, "eligible_count": 1,
     "first_noncontracting_ell": 7},
)


class CheckFailure(Exception):
    pass


def require(condition, message):
    """Do not let Python -O disable verification."""
    if not condition:
        raise CheckFailure(message)


def ceil_fraction(q):
    return -((-q.numerator) // q.denominator)


def pow10(exponent):
    return F(10 ** exponent) if exponent >= 0 else F(1, 10 ** (-exponent))


def decimal_exponent(q):
    require(q > 0, "Scientific formatting requires a positive rational")
    exponent = len(str(q.numerator)) - len(str(q.denominator))
    while q < pow10(exponent):
        exponent -= 1
    while q >= pow10(exponent + 1):
        exponent += 1
    return exponent


def directed_interval(lower, upper=None, places=60):
    """Exact outward rounding: decimal endpoints are rational grid points."""
    if upper is None:
        upper = lower
    require(0 < lower <= upper, "Invalid positive interval")
    exponent = decimal_exponent(lower)
    grid_exponent = exponent - places
    scaled_lo, scaled_hi = lower / pow10(grid_exponent), upper / pow10(grid_exponent)
    lo_integer = scaled_lo.numerator // scaled_lo.denominator
    hi_integer = ceil_fraction(scaled_hi)
    require(F(lo_integer) * pow10(grid_exponent) <= lower,
            "Lower decimal rounded inward")
    require(upper <= F(hi_integer) * pow10(grid_exponent),
            "Upper decimal rounded inward")

    def text(value):
        whole, fractional = divmod(value, 10 ** places)
        return f"{whole}.{fractional:0{places}d}e{exponent:+d}"

    return {
        "lower": text(lo_integer), "upper": text(hi_integer),
        "endpoint_integers": [str(lo_integer), str(hi_integer)],
        "grid_power_of_ten": grid_exponent,
        "interpretation": "closed outward enclosure; integer times 10^grid_power_of_ten",
    }


def fraction_record(q, decimal=True):
    result = {"numerator": str(q.numerator), "denominator": str(q.denominator),
              "fraction": str(q)}
    if decimal and q > 0:
        result["directed_decimal"] = directed_interval(q)
    return result


def log_power_interval(x, terms=12):
    """S_m < -ln(1-x) < S_m + x^(m+1)/((m+1)(1-x))."""
    require(0 < x < 1 and terms >= 1, "Invalid log-series input")
    partial = sum((x ** k / k for k in range(1, terms + 1)), F(0))
    remainder_cap = x ** (terms + 1) / ((terms + 1) * (1 - x))
    return partial, partial + remainder_cap


def log_atanh_interval(x, terms=12):
    """A second exact series, using r=x/(2-x), with a strict tail cap."""
    r = x / (2 - x)
    require(0 < r < 1 and terms >= 1, "Invalid atanh-series input")
    partial = 2 * sum((r ** (2 * j + 1) / (2 * j + 1)
                       for j in range(terms)), F(0))
    remainder_cap = 2 * r ** (2 * terms + 1) / ((2 * terms + 1) * (1 - r * r))
    return partial, partial + remainder_cap


def named_bounds(a, N):
    """The explicit row formulas, separate from their generic derivation."""
    if a == 0:
        return ((4 * N + 1) / (8 * N * N),
                (4 * N - 1) / (4 * N * (2 * N - 1)),
                1 / (2 * N - 1))
    if a == 1:
        return (3 * (8 * N + 3) / (64 * N * N),
                3 * (8 * N - 3) / (16 * N * (4 * N - 3)),
                3 / (8 * N - 6))
    return (63 * (128 * N + 63) / (40960 * N * N),
            63 * (128 * N - 63) / (640 * N * (64 * N - 63)),
            63 / (320 * N - 315))


def compositions(total):
    if total == 0:
        yield ()
    else:
        for head in range(1, total + 1):
            for rest in compositions(total - head):
                yield (head,) + rest


def bridge_data(word):
    H, s = 0, 0
    for k in word:
        H, s = 3 * H + (2 ** (k - 1) - 1) * 2 ** s, s + k
    return H, s, s - len(word), F(H, 2 ** (s - 1))


def equality_audit(row):
    """Exact finite part + checked analytic-tail constants, not a word cutoff."""
    a, b, t, C, T = (row[k] for k in ("a", "b", "t", "C", "T"))
    require(T == ceil_fraction(t * C * (4 - b) / (b * (4 - C))),
            "Tail resource formula mismatch")
    endpoint_parameters = (F(0), F(1, 4))
    tail_margins = [b / (t * (1 - b * v)) - C / (T * (1 - C * v))
                    for v in endpoint_parameters]
    require(all(margin >= 0 for margin in tail_margins),
            "Analytic tail derivative comparison fails")
    total, eligible, equality_words = 0, 0, []
    for resource in range(1, T):
        for comp in compositions(resource):
            total += 1
            word = tuple(part + 1 for part in comp)
            H, s, cost, B = bridge_data(word)
            require(cost == resource, "Resource reconstruction mismatch")
            if H % (3 ** a):
                continue
            eligible += 1
            margins = [b / (t * (1 - b * v)) - B / (cost * (1 - B * v))
                       for v in endpoint_parameters]
            require(all(margin >= 0 for margin in margins),
                    f"Joint derivative endpoint fails at a={a}, word={word}")
            if all(margin == 0 for margin in margins):
                equality_words.append(word)
    require(total == row["small_count"] and eligible == row["eligible_count"],
            "Bridge enumeration coverage mismatch")
    require(equality_words == [row["bridge"]], "Extremizer is not unique")

    word = row["bridge"]
    first = row["first_noncontracting_ell"]
    multiplier = lambda ell: F(3 ** (ell + len(word)), 2 ** (ell + sum(word)))
    require(multiplier(first) >= 1, "Infinite ascent tail is not noncontracting")
    fixed_points = []
    admissible_heights = []
    for ell in range(1, first):
        A = multiplier(ell)
        require(A < 1, "Missing start of noncontracting tail")
        z = b / (1 - A)
        fixed_points.append({"ell": ell, "multiplier": fraction_record(A, False),
                             "z": fraction_record(z, False), "z_at_least_4": z >= 4})
        if z >= 4:
            require(z.denominator != 1, "Unexpected integer equality witness")
            admissible_heights.append(z)
    expected = ([], [F(24, 5)], [F(1152, 233)])[a]
    require(admissible_heights == expected, "Fixed-boundary classification mismatch")
    return {
        "a": a, "b": fraction_record(b, False), "t": t,
        "strict_bridge_offset_cap_C": fraction_record(C, False),
        "tail_resource_T": T,
        "tail_derivative_margins_at_0_and_1_over_4":
            [fraction_record(v, False) for v in tail_margins],
        "small_compositions": total, "eligible_small_compositions": eligible,
        "unique_joint_equality_bridge": list(word),
        "fixed_boundary_cases_before_multiplier_reaches_1": fixed_points,
        "first_noncontracting_ell": first,
        "ascent_tail_multiplier_ratio": "3/2",
        "conclusion": "No positive integer complete-return cycle can attain rho=R_a(Z).",
        "scope": "Infinite bridge tail uses B<C from the cited paper and the proof in the note.",
    }


def evaluation(row, N):
    N = F(N)
    a, b, t = row["a"], row["b"], row["t"]
    require(N >= 4, "Height assumption N>=4 is required")
    x = b / N
    L = (x + x * x / 2) / t
    U = (x + x * x / (2 * (1 - x))) / t
    old = x / (t * (1 - x))
    require((L, U, old) == named_bounds(a, N), "Explicit row formula mismatch")
    require(U - L == b ** 3 / (2 * t * N ** 2 * (N - b)), "Width identity")
    require(old - U == b ** 2 / (2 * t * N * (N - b)), "Improvement identity")
    require((old - U) / old == b / (2 * N), "Relative improvement identity")

    power = tuple(v / t for v in log_power_interval(x))
    atanh = tuple(v / t for v in log_atanh_interval(x))
    lo, hi = max(power[0], atanh[0]), min(power[1], atanh[1])
    require(L < lo < hi < U < old, "Strict rational/log sandwich is not certified")
    lower_gap_lo = x ** 3 / (3 * t)
    lower_gap_hi = x ** 3 / (3 * t * (1 - x))
    upper_gap_lo = x ** 3 / (6 * t * (1 - x))
    upper_gap_hi = x ** 3 / (6 * t * (1 - x) ** 2)
    require(lower_gap_lo < lo - L < hi - L < lower_gap_hi,
            "Integral lower-bound remainder comparison fails")
    require(upper_gap_lo < U - hi < U - lo < upper_gap_hi,
            "Integral upper-bound excess comparison fails")

    return {
        "a": a, "N": str(N), "b": fraction_record(b, False), "t": t,
        "L_second_order_lower": fraction_record(L),
        "U_new_rational_exclusion_threshold": fraction_record(U),
        "C_old_rational_exclusion_threshold": fraction_record(old),
        "R_logarithmic_threshold": {
            "strict_lower": fraction_record(lo, False),
            "strict_upper": fraction_record(hi, False),
            "directed_decimal": directed_interval(lo, hi),
            "power_series_terms": 12, "atanh_series_terms": 12,
            "power_series_interval": [fraction_record(v, False) for v in power],
            "atanh_series_interval": [fraction_record(v, False) for v in atanh],
        },
        "exact_sandwich_width_U_minus_L": fraction_record(U - L),
        "exact_improvement_C_minus_U": fraction_record(old - U),
        "exact_relative_improvement": fraction_record((old - U) / old),
        "excess_U_minus_R": {
            "strict_lower": fraction_record(U - hi, False),
            "strict_upper": fraction_record(U - lo, False),
            "directed_decimal": directed_interval(U - hi, U - lo),
            "integral_strict_lower": fraction_record(upper_gap_lo, False),
            "integral_strict_upper": fraction_record(upper_gap_hi, False),
        },
        "display_intervals": {
            "U": directed_interval(U, places=15),
            "R": directed_interval(lo, hi, places=15),
            "C": directed_interval(old, places=15),
            "C_minus_U": directed_interval(old - U, places=12),
            "relative_improvement": directed_interval((old - U) / old, places=12),
            "U_minus_R": directed_interval(U - hi, U - lo, places=12),
        },
        "checks": {
            "strict_L_lt_R_lt_U_lt_C": True,
            "explicit_row_formula": True,
            "remainder_integral_bounds": True,
            "rho_equal_to_U_is_excluded": True,
            "rho_at_least_L_is_not_an_exclusion_from_this_sandwich": True,
            "rho_at_least_U_is_sufficient_not_necessary": True,
        },
    }


def sha256_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_report():
    inputs = {}
    for relative, expected in INPUT_HASHES.items():
        actual = sha256_file(ROOT / relative)
        require(actual == expected, f"Bound adapted-note hash changed: {relative}")
        inputs[relative] = actual
    for filename in ("rho_scaling_note.md", "rho_scaling_check.py"):
        inputs[(HERE / filename).relative_to(ROOT).as_posix()] = sha256_file(HERE / filename)
    boundary_checks = []
    for row in ROWS:
        for N in (F(4), F(9, 2)):
            evaluation(row, N)
            boundary_checks.append({"a": row["a"], "N": str(N), "passed": True})
    result = {
        "schema": "a11-rho-scaling-exact-rational-v1",
        "status": "all exact-rational checks passed",
        "input_sha256": inputs,
        "publication_adaptation": {
            "live_pinned_input": "research/extension6/rho_scaling_note.md",
            "historical_source_sha256": HISTORICAL_SOURCE_HASHES,
            "historical_hashes_are_not_live_input_requirements": True,
            "mathematical_checks_unchanged_from_original": True,
            "scope": "Note and code bindings plus exact arithmetic; mutable publication excerpts are reviewed separately.",
        },
        "proof_scope": {
            "premises": "positive integer complete-return cycle; a*>=a; Z>=N>=4; rho>0",
            "a_values": [0, 1, 2], "return_count_bound": None,
            "height_2_32": "Uses the two completed local descent computations reported by the source; not rerun here.",
            "height_2_71": "Additionally assumes the source's cited published external verification; not rerun here.",
            "not_claimed": ["global exclusion for unbounded p and arbitrarily small positive rho",
                            "existence of cycles compatible with a necessary bound",
                            "Z asymptotic to the envelope for actual cycles",
                            "a formal proof of the analytic inequalities by finite testing"],
        },
        "universal_formulas_proved_in_note": {
            "L": "b(2N+b)/(2tN^2)",
            "R": "-ln(1-b/N)/t",
            "U": "b(2N-b)/(2tN(N-b))",
            "C_old": "b/(t(N-b))",
            "strict_chain": "L<R<U<C_old",
            "width": "U-L=b^3/(2tN^2(N-b))",
            "improvement": "C_old-U=b^2/(2tN(N-b))",
            "relative_improvement": "(C_old-U)/C_old=b/(2N)",
            "height_envelope": "H(rho)=b/(1-exp(-t*rho))",
            "height_asymptotic": "H(rho)=b/(t*rho)+b/2+O(rho); Z<=H does not imply Z~H",
            "integer_equality_refinement": "rho<R_a(Z)<=R_a(N), hence rho>=R_a(N) is excluded",
        },
        "equality_audits": [equality_audit(row) for row in ROWS],
        "small_height_sanity_checks": boundary_checks,
        "evaluations": [dict(evaluation(row, 2 ** bits), height_bits=bits)
                        for bits in (32, 71) for row in ROWS],
        "arithmetic": "fractions.Fraction and integer floor/ceiling only; decimal brackets are outward rounded",
        "series_proofs": {
            "power": "sum(k=1..m,x^k/k)<-ln(1-x)<sum+x^(m+1)/((m+1)(1-x))",
            "atanh": "r=x/(2-x); 2sum(j=0..m-1,r^(2j+1)/(2j+1)) with strict tail <2r^(2m+1)/((2m+1)(1-r^2))",
            "analytic_basis": "Geometric-series integration with a positive integral remainder; see the note.",
        },
    }
    canonical = json.dumps(result, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    result["payload_sha256_without_this_field"] = hashlib.sha256(canonical).hexdigest()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare regenerated bytes with saved JSON without writing")
    args = parser.parse_args()
    report = build_report()
    encoded = (json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    target = HERE / "rho_scaling_check.json"
    if args.check:
        require(target.is_file(), "Saved JSON does not exist; run without --check first")
        require(target.read_bytes() == encoded, "Saved JSON differs from deterministic regeneration")
        print("PASS: deterministic JSON and all exact-rational checks")
    else:
        target.write_bytes(encoded)
        print(f"PASS: wrote {target.relative_to(ROOT)} ({len(encoded)} bytes)")
    print(f"JSON SHA-256: {hashlib.sha256(encoded).hexdigest()}")
    for relative, digest in report["input_sha256"].items():
        print(f"{digest}  {relative}")
    for value in report["evaluations"]:
        display = value["display_intervals"]
        fmt = lambda key: '[' + display[key]['lower'] + ', ' + display[key]['upper'] + ']'
        print(f"N=2^{value['height_bits']}, a={value['a']}: U={fmt('U')}; C-U={fmt('C_minus_U')}; U-R={fmt('U_minus_R')}")


if __name__ == "__main__":
    main()

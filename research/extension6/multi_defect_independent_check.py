#!/usr/bin/env python3
"""Independent exact audit of the three fixed-bridge, long-zero-run theorem.

No author checker is imported or executed.  Template constants are reconstructed
from ordinary (3*n+1)/2**e steps.  Finite endpoints use an integer recurrence,
not floating logarithms or a proposed endpoint supplied by another program.
The mathematical tail and scope are explained in multi_defect_independent_review.md.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path
import sys
import time


TEMPLATES = (
    {"a": 0, "ell": 1, "bridge": (2, 2), "expected": (27, 32, 7, 7)},
    {"a": 1, "ell": 2, "bridge": (3,), "expected": (27, 32, 6, 1)},
    {"a": 2, "ell": 6, "bridge": (2, 5), "expected": (6561, 8192, 2016, 7)},
)
P_STOP = 8192


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def ordinary_affine(exponents):
    """Return M, B, W with B*n_out=M*n_in+W via ordinary steps."""
    multiplier, denominator, additive = 1, 1, 0
    for exponent in exponents:
        require(exponent >= 1, "invalid ordinary exponent")
        additive = 3 * additive + denominator
        multiplier *= 3
        denominator <<= exponent
    return multiplier, denominator, additive


def y_affine(exponents):
    multiplier, denominator, additive = ordinary_affine(exponents)
    shifted = denominator - multiplier + additive
    require(shifted % 4 == 0, "ordinary composition did not induce integral y offset")
    return multiplier, denominator, shifted // 4


def strip_two_three(value):
    for prime in (2, 3):
        while value % prime == 0:
            value //= prime
    return value


def reconstruct(spec):
    A, b, J = y_affine((1,) * spec["ell"] + spec["bridge"])
    j = strip_two_three(J)
    require((A, b, J, j) == spec["expected"], "template reconstruction mismatch")
    require(A < b and 2 * b < 3 * A, "required 0<eta<1 inequalities fail")
    q = spec["ell"] + len(spec["bridge"])
    d0 = spec["ell"] + sum(spec["bridge"])
    require(d0 < 3 * q and q <= 8 and j < b, "tail template hypotheses fail")
    for defect in range(9):
        observed = y_affine((1,) * (spec["ell"] + defect) + spec["bridge"])
        require(observed == (A * 3**defect, b * 2**defect, J * 2**defect),
                "extended ordinary block disagrees with proposed affine block")
    return {"a": spec["a"], "ell": spec["ell"], "bridge": list(spec["bridge"]),
            "q": q, "d0": d0, "A": A, "b": b, "J": J, "j": j}


def endpoint_scan(template, p_stop):
    """Maintain U=2**T*b**p,V=3**T*A**p; increment T only by integer signs."""
    A, b, j = (template[k] for k in ("A", "b", "j"))
    U, V, two_T, three_T, T = 1, 1, 1, 1, 0
    span_power, previous_span = 1, 1
    digest = hashlib.sha256()
    author_format_digest = hashlib.sha256()
    endpoints, covered_pairs, empty, failures = 0, 0, [], []
    minimum = None
    t_sequence = []
    max_delta_bits = max_bound_bits = 0
    for p in range(1, p_stop):
        U *= b
        V *= A
        previous_T = T
        while 2 * U > 3 * V:
            U *= 2
            V *= 3
            two_T *= 2
            three_T *= 3
            T += 1
        require(U > V and 2 * U < 3 * V, f"endpoint signs fail a={template['a']} p={p}")
        require(T - previous_T in (0, 1) and T < p, "cursor or T<p invariant fails")
        if p == 1:
            require(T == 0, "p=1 unexpectedly has positive defect")
            continue
        span = 3 * p // 4
        require(span - previous_span in (0, 1), "span recurrence increment fails")
        if span != previous_span:
            span_power *= b
        previous_span = span
        t_sequence.append(T)
        delta = U - V
        require(gcd(delta, 6) == 1, "cannot cancel 2 and 3 from the residual")
        digest.update(f"{p},{T},{span},{delta:x}\n".encode("ascii"))
        if T == 0:
            empty.append(p)
            continue
        bound = j * span_power * (three_T - two_T)
        require(bound > 0, "positive defect has nonpositive bound")
        digest.update(f"{bound:x}\n".encode("ascii"))
        # Match only the documented author JSON serialization, not its algorithm:
        # each integer is a 4-byte big-endian byte-count followed by its bytes.
        for integer in (p, T, span, delta, bound):
            byte_count = max(1, (integer.bit_length() + 7) // 8)
            author_format_digest.update(byte_count.to_bytes(4, "big"))
            author_format_digest.update(integer.to_bytes(byte_count, "big"))
        endpoints += 1
        covered_pairs += T
        max_delta_bits = max(max_delta_bits, delta.bit_length())
        max_bound_bits = max(max_bound_bits, bound.bit_length())
        if delta <= bound:
            failures.append({"p": p, "T": T, "s": span,
                             "delta": str(delta), "bound": str(bound)})
        if minimum is None or delta * minimum["denominator"] < bound * minimum["numerator"]:
            divisor = gcd(delta, bound)
            minimum = {"p": p, "T": T, "s": span,
                       "numerator": delta // divisor, "denominator": bound // divisor,
                       "delta": delta, "bound": bound}
        if p <= 24 or p in (127, 511, 2047, 8191):
            # Sparse independent power reconstruction audits the cursor invariant.
            require(U == b**p * 2**T and V == A**p * 3**T, "cursor reconstruction fails")
            require(span_power == b ** (span - 1), "span power reconstruction fails")
    require(not failures, f"finite magnitude failure(s): {failures}")
    return {"template": template, "p_min": 2, "p_max": p_stop - 1,
            "endpoint_count": endpoints, "covered_positive_p_T_pairs": covered_pairs,
            "empty_p_values": empty, "magnitude_failures": failures,
            "minimum_delta_over_bound": minimum,
            "maximum_delta_bit_length": max_delta_bits,
            "maximum_bound_bit_length": max_bound_bits,
            "endpoint_stream_sha256": digest.hexdigest(),
            "author_format_endpoint_sha256": author_format_digest.hexdigest(),
            "T_max_sequence_from_p2": t_sequence}


def weak_compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in weak_compositions(total - first, length - 1):
            yield (first,) + rest


def rotate_zero_run_first(defects):
    p = len(defects)
    require(any(defects), "all-zero word has no positive span")
    best_start, best_length = 0, 0
    for start in range(p):
        length = 0
        while length < p and defects[(start + length) % p] == 0:
            length += 1
        if length > best_length:
            best_start, best_length = start, length
    rotated = defects[best_start:] + defects[:best_start]
    return rotated, best_length


def word_identity_checks(spec, template, max_p=10):
    A, b, J, j = (template[k] for k in ("A", "b", "J", "j"))
    h = b - A
    tested = eligible = all_zero = rational_denominators_nontrivial = two_defect_words = 0
    legacy_alternating = None
    for p in range(1, max_p + 1):
        for T in range(p):
            delta = b**p * 2**T - A**p * 3**T
            if delta <= 0:
                continue
            for defects in weak_compositions(T, p):
                tested += 1
                if T == 0:
                    all_zero += 1
                    closure = Fraction(J, h)
                    require(closure.denominator > 1, "all-zero fixed point is integer")
                    continue
                rotated, zeros = rotate_zero_run_first(defects)
                span = rotated[zeros:]
                s = len(span)
                exponents = tuple(itertools.chain.from_iterable(
                    (1,) * (spec["ell"] + defect) + spec["bridge"] for defect in rotated))
                total_A, total_b, W_y = y_affine(exponents)
                require(total_b - total_A == delta, "ordinary-word gap mismatch")
                F, prefix_denominator = 0, 1
                for defect in span:
                    F = A * 3**defect * F + (3**defect - 2**defect) * prefix_denominator
                    prefix_denominator *= b * 2**defect
                explicit_F = 0
                telescope_sum = 0
                for index, defect in enumerate(span):
                    left = sum(span[:index])
                    right = sum(span[index + 1:])
                    weight = (3**defect - 2**defect) * 2**left * 3**right
                    explicit_F += weight * b**index * A**(s - 1 - index)
                    telescope_sum += weight
                require(F == explicit_F > 0, "residual composition mismatch")
                require(telescope_sum == 3**T - 2**T, "telescoping identity fails")
                require(h * W_y - J * delta == b**zeros * J * A * F,
                        "shifted-v elimination identity fails")
                require(F <= b**(s - 1) * (3**T - 2**T), "span bound fails")
                require(((J * A * F) % delta == 0) == ((j * F) % delta == 0),
                        "unit cancellation equivalence fails")
                reduced_denominator = delta // gcd(delta, W_y)
                require(reduced_denominator // gcd(reduced_denominator, h)
                        == delta // gcd(delta, j * F), "exact denominator identity fails")
                if sum(defect > 0 for defect in defects) <= 2:
                    two_defect_words += 1
                    require(s <= 3 * p // 4, "two-defect word outside claimed span")
                if s <= 3 * p // 4:
                    eligible += 1
                    require(delta > j * F, "small eligible word fails exact residual exclusion")
                    require(reduced_denominator > 1, "small eligible word closes integrally")
                    rational_denominators_nontrivial += 1
                if template["a"] == 2 and defects == (1, 0, 1, 0):
                    two_block_A, two_block_b, two_block_W = y_affine(
                        (1,) * (spec["ell"] + 1) + spec["bridge"]
                        + (1,) * spec["ell"] + spec["bridge"])
                    two_delta = two_block_b - two_block_A
                    denominator_two = two_delta // gcd(two_delta, two_block_W)
                    require(denominator_two == reduced_denominator,
                            "repeated two-block word changed reduced denominator")
                    require(zeros == 1 and s == 3 and s <= 3 * p // 4,
                            "alternating p=4 word not directly in strengthened theorem")
                    legacy_alternating = {"p": p, "defects": list(defects), "T": T,
                                          "longest_zero_run": zeros, "span": s,
                                          "covered_directly": True,
                                          "two_block_delta": two_delta,
                                          "two_block_denominator": denominator_two,
                                          "four_block_denominator": reduced_denominator}
    return {"max_p": max_p, "positive_gap_words_checked": tested,
            "all_zero_words_checked": all_zero,
            "nonzero_eligible_words_checked": eligible,
            "positive_words_with_at_most_two_defects": two_defect_words,
            "nontrivial_denominators_verified": rational_denominators_nontrivial,
            "all_zero_fixed_point": str(Fraction(J, h)),
            "legacy_a2_p4_alternating_check": legacy_alternating}


def spread_scope_check(spec, template):
    """Audit one supplied scope witness; perform no search over new parameters."""
    p, T = 284, 119
    defects = tuple((index + 1) * T // p - index * T // p for index in range(p))
    A, b, J, j = (template[key] for key in ("A", "b", "J", "j"))
    require(set(defects) == {0, 1} and sum(defects) == T and gcd(p, T) == 1,
            "supplied spread word or primitivity check fails")
    exponents = tuple(itertools.chain.from_iterable(
        (1,) * (spec["ell"] + defect) + spec["bridge"] for defect in defects))
    total_A, total_b, W = y_affine(exponents)
    delta = total_b - total_A
    require(delta == b**p * 2**T - A**p * 3**T > 0, "spread witness gap fails")
    require(gcd(delta, j) == 1, "spread witness cannot further cancel j")
    minimum = None
    starts, largest_zero_run = 0, 0
    for start, defect in enumerate(defects):
        if defect == 0:
            continue
        rotated = defects[start:] + defects[:start]
        span_length = p
        while rotated[span_length - 1] == 0:
            span_length -= 1
        zeros = p - span_length
        largest_zero_run = max(largest_zero_run, zeros)
        F, prefix_denominator = 0, 1
        for value in rotated[:span_length]:
            F = A * 3**value * F + (3**value - 2**value) * prefix_denominator
            prefix_denominator *= b * 2**value
        require(F > delta and F % delta != 0,
                "supplied witness does not obstruct all span magnitude tests")
        starts += 1
        if minimum is None or F < minimum[0]:
            minimum = F, start, span_length, zeros
    require(starts == T and largest_zero_run == 2 < (p + 3) // 4,
            "spread witness unexpectedly meets span theorem hypothesis")
    F, start, span_length, zeros = minimum
    require((start, span_length, zeros) == (105, 282, 2), "scope witness minimum mismatch")
    denominator = delta // gcd(delta, W)
    require(denominator == delta, "spread witness full reduced denominator differs")
    return {"a": template["a"], "p": p, "T": T, "primitive_by_coprime_p_T": True,
            "checked_defect_start_rotations": starts, "largest_zero_run": largest_zero_run,
            "required_zero_run": (p + 3) // 4, "outside_span_theorem": True,
            "minimum_start": start, "minimum_span": span_length,
            "minimum_F": str(F), "delta": str(delta),
            "minimum_F_over_delta": str(Fraction(F, delta)),
            "minimum_remainder": str(F % delta), "reduced_denominator": str(denominator),
            "conclusion": "Every supplied word span residual exceeds Delta, yet "
                          "all fail divisibility. This diagnoses the magnitude test, not a cycle."}


def replay_note_words(specs, templates):
    supplied_words = ((0,), (0, 0, 1), (1, 0, 1, 0, 0), (1, 1, 0, 0, 0),
                      (1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0))
    cases = [(spec, template, defects)
             for spec, template in zip(specs, templates) for defects in supplied_words]
    cases.append((specs[0], templates[0], tuple((i + 1) * 119 // 284 - i * 119 // 284
                                               for i in range(284))))
    rows = []
    for spec, template, defects in cases:
        exponent_blocks = [(1,) * (spec["ell"] + defect) + spec["bridge"] for defect in defects]
        exponents = tuple(itertools.chain.from_iterable(exponent_blocks))
        A_total, b_total, W = y_affine(exponents)
        delta = b_total - A_total
        require(delta > 0, "supplied rational replay has nonpositive gap")
        y0 = Fraction(W, delta)
        initial = current = 4 * y0 - 1
        denominator = current.denominator
        step_count = 0
        for block in exponent_blocks:
            boundary_y = (current + 1) / 4
            value = boundary_y.numerator
            label = 0
            while value % 3 == 0:
                value //= 3
                label += 1
            require(boundary_y.denominator % 3 != 0 and label == template["a"],
                    "rational boundary ternary label mismatch")
            for exponent in block:
                numerator = 3 * current.numerator + current.denominator
                exact_exponent = (numerator & -numerator).bit_length() - 1
                require(exact_exponent == exponent and current.denominator % 2 == 1,
                        "rational replay ordinary binary exponent mismatch")
                current = Fraction(numerator, current.denominator * 2**exponent)
                require(current > 0 and current.numerator % 2 == 1,
                        "rational replay is not positive odd")
                require(current.denominator == denominator, "common denominator changed")
                step_count += 1
        require(current == initial and denominator > 1, "rational replay closure or nonintegrality fails")
        rows.append({"a": template["a"], "p": len(defects), "T": sum(defects),
                     "ordinary_steps": step_count, "common_denominator_bits": denominator.bit_length(),
                     "closed": True})
    require(len(rows) == 16 and sum(row["ordinary_steps"] for row in rows) == 1365,
            "supplied replay word or step total mismatch")
    require(2**23 < 3**15 and 2**55 < 3**35, "eta<3/4 integer comparisons fail")
    require(2 * pow(3, -1, 233) % 233 == 156, "support-congruence residue mismatch")
    order = next(index for index in range(1, 233) if pow(156, index, 233) == 1)
    require(order == 232, "support-congruence order mismatch")
    return {"word_count": len(rows), "ordinary_step_count": sum(row["ordinary_steps"] for row in rows),
            "rows": rows, "eta_less_than_three_quarters": True,
            "mod233_residue": 156, "mod233_order": order}


def rational_string(value):
    return f"{value.numerator}/{value.denominator}"


def exact_tail_checks(templates):
    # ln 3 = 2 sum_{k>=0} (1/2)^(2k+1)/(2k+1) > 13/12.
    log3_lower = 2 * (Fraction(1, 2) + Fraction(1, 24))
    require(log3_lower == Fraction(13, 12), "log3 lower bound arithmetic")
    # e^(7/10)>2, already from terms n=0..3.  Hence ln2<7/10.
    factorial = 1
    exp_point7_lower = Fraction(0)
    exp4_lower = Fraction(0)
    for n in range(6):
        if n:
            factorial *= n
        if n <= 3:
            exp_point7_lower += Fraction(7, 10)**n / factorial
        exp4_lower += Fraction(4)**n / factorial
    require(exp_point7_lower > 2, "ln2 upper bound arithmetic")
    require(exp4_lower > 36, "ln36<4 arithmetic")
    slopes = []
    for template in templates:
        slope = template["q"] * log3_lower - Fraction(3, 4) * template["d0"] * Fraction(7, 10)
        require(slope >= Fraction(5, 8), "template tail slope too small")
        slopes.append({"a": template["a"], "strict_slope_lower_bound": rational_string(slope)})
    h0 = Fraction(4) + 13 * Fraction(7, 10) + Fraction(19, 50)
    margin = Fraction(5, 8) * P_STOP - 28 * h0**2
    derivative = 56 * h0 / P_STOP
    require(h0 == Fraction(337, 25), "tail h0 mismatch")
    require(margin == Fraction(20068, 625) and margin > 0, "tail margin fails")
    require(derivative == Fraction(2359, 25600) and derivative < Fraction(5, 8),
            "tail derivative fails")
    require(h0 > 10, "maximum constant branch not bounded by h0")
    two_defect_checks = []
    for p in range(3, 8193):
        min_largest_gap = (p - 1) // 2  # ceil((p-2)/2)
        required_gap = (p + 3) // 4
        require(min_largest_gap >= required_gap, "two-defect gap corollary fails")
        if p <= 8:
            two_defect_checks.append({"p": p, "minimum_largest_gap": min_largest_gap,
                                      "required_gap": required_gap})
    return {"p0": P_STOP, "log3_strict_lower_bound": rational_string(log3_lower),
            "exp_0_7_partial_sum": rational_string(exp_point7_lower),
            "exp_4_partial_sum": rational_string(exp4_lower),
            "template_slope_bounds": slopes, "h0": rational_string(h0),
            "endpoint_positive_margin": rational_string(margin),
            "derivative_upper_bound": rational_string(derivative),
            "target_slope": "5/8", "two_defect_small_p_gap_checks": two_defect_checks,
            "two_defect_p2_exclusion": "T>=2 contradicts T<p=2",
            "analytic_hypotheses": [
                "Laurent bound from frozen proof, D<3Q, Q<9p, delta>0",
                "(ln(36p)+19/50)/p decreases for p>=8192",
                "constant branch derivative 0; logarithmic branch derivative <5/8",
                "tail proof covers every real p>=8192, not a sampled tail"]}


def compare_author(report, json_path, source_path, note_path):
    """Compare saved results only; no execution or import of the author source."""
    require(source_path is not None, "--author-source required with --author-json")
    author = json.loads(json_path.read_text(encoding="utf-8"))
    require(author["status"] == "PASS", "author result is not PASS")
    require(author["source_sha256"] == sha256_file(source_path), "author source digest mismatch")
    indexed = {row["a"]: row for row in author["finite_endpoints"]}
    require(set(indexed) == {0, 1, 2} and len(author["finite_endpoints"]) == 3,
            "author endpoint family coverage differs")
    compared = []
    for row in report["finite_results"]:
        a = row["template"]["a"]
        other = indexed[a]
        require(other["checked_nonempty_endpoints"] == row["endpoint_count"], "endpoint count mismatch")
        require(other["covered_positive_T_values"] == row["covered_positive_p_T_pairs"], "pair count mismatch")
        require(other["endpoint_sha256"] == row["author_format_endpoint_sha256"], "exact endpoint stream mismatch")
        require(other["strict_size_failures"] == row["magnitude_failures"] == [], "finite failure mismatch")
        ours, theirs = row["minimum_delta_over_bound"], other["minimum_delta_over_upper"]
        require(all(ours[key] == theirs[key] for key in ("p", "T", "s")), "minimum location mismatch")
        require(Fraction(theirs["value"]) == Fraction(ours["numerator"], ours["denominator"]),
                "minimum exact ratio mismatch")
        compared.append({"a": a, "endpoint_count": row["endpoint_count"],
                         "endpoint_sha256": row["author_format_endpoint_sha256"],
                         "counts_minimum_and_exact_stream_match": True})
    tail = author["tail"]
    require(tail["p0"] == P_STOP and tail["span_fraction"] == "3/4", "author tail scope differs")
    for theirs, ours in (("h0", "h0"), ("endpoint_margin", "endpoint_positive_margin"),
                         ("derivative_upper", "derivative_upper_bound")):
        require(Fraction(tail[theirs]) == Fraction(report["tail_rational_checks"][ours]),
                "author tail rational comparison mismatch")
    word_rows = {row["a"]: row for row in author["small_exhaustive"]}
    for template, own in zip(report["finite_results"], report["small_word_checks"]):
        other = word_rows[template["template"]["a"]]
        require(other["p_max"] == own["max_p"], "small-word range mismatch")
        for author_key, own_key in (("words", "positive_gap_words_checked"),
                                    ("all_base_words", "all_zero_words_checked"),
                                    ("covered_by_span_theorem", "nonzero_eligible_words_checked"),
                                    ("at_most_two_defects", "positive_words_with_at_most_two_defects")):
            require(other["counts"][author_key] == own[own_key], f"small-word count mismatch: {author_key}")
    require(report["supplementary_note_checks"]["rows"] == author["ordinary_replays"],
            "independent ordinary rational replay metadata differs")
    spread_own, spread_other = report["supplied_spread_scope_witness"], author["spread_obstruction"]
    require(spread_other["number_of_defect_start_rotations"] == spread_own["checked_defect_start_rotations"],
            "spread witness rotation count mismatch")
    for theirs, ours in (("F", "minimum_F"), ("Delta", "delta"),
                         ("remainder", "minimum_remainder"), ("start", "minimum_start"),
                         ("s", "minimum_span")):
        require(spread_other["minimum_span_residual"][theirs] == spread_own[ours],
                "spread witness exact minimum mismatch")
    require(spread_other["common_denominator"] == spread_own["reduced_denominator"],
            "spread witness denominator mismatch")
    snapshots = {"author_json": {"path": str(json_path), "sha256": sha256_file(json_path)},
                 "author_source": {"path": str(source_path), "sha256": sha256_file(source_path)}}
    if note_path is not None:
        snapshots["author_note"] = {"path": str(note_path), "sha256": sha256_file(note_path)}
    return {"status": "PASS", "compared_families": compared,
            "tail_rationals_match": True, "small_word_counts_match": True,
            "supplied_spread_witness_matches": True, "ordinary_rational_replays_match": True,
            "snapshots": snapshots, "author_checker_imported_or_executed": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--author-json", type=Path)
    parser.add_argument("--author-source", type=Path)
    parser.add_argument("--author-note", type=Path)
    args = parser.parse_args()
    require(not args.output.exists(), "refusing to overwrite existing audit output")
    started = time.monotonic()
    templates = [reconstruct(spec) for spec in TEMPLATES]
    endpoint_results = []
    for template in templates:
        row = endpoint_scan(template, P_STOP)
        endpoint_results.append(row)
        print(f"a={template['a']}: {row['endpoint_count']} endpoints, "
              f"{row['covered_positive_p_T_pairs']} positive (p,T) pairs, no exceptions", flush=True)
    words = [word_identity_checks(spec, template) for spec, template in zip(TEMPLATES, templates)]
    tail = exact_tail_checks(templates)
    report = {"status": "PASS", "scope": "three fixed-bridge templates; p>=2; "
              "nonnegative defects with a cyclic zero run >=ceil(p/4); all-zero case separate",
              "finite_limit_exclusive": P_STOP,
              "source_file": Path(__file__).name, "source_sha256": sha256_file(__file__),
              "frozen_inputs": [
                  {"path": str(path), "sha256": sha256_file(path)}
                  for path in (
                      Path(__file__).resolve().parents[2] / "A11-Induced-Collatz-Cycle-Analysis/research/extension5/adaptive_proof_note.md",)],
              "python_version": sys.version, "algorithm": "exact integer cursor recurrence; "
              "ordinary-step template reconstruction; no author checker import",
              "endpoint_count": sum(row["endpoint_count"] for row in endpoint_results),
              "covered_positive_p_T_pairs": sum(row["covered_positive_p_T_pairs"] for row in endpoint_results),
              "finite_results": endpoint_results, "small_word_checks": words,
              "supplied_spread_scope_witness": spread_scope_check(TEMPLATES[0], templates[0]),
              "supplementary_note_checks": replay_note_words(TEMPLATES, templates),
              "tail_rational_checks": tail,
              "elapsed_seconds": time.monotonic() - started}
    if args.author_json is not None:
        report["author_comparison"] = compare_author(report, args.author_json, args.author_source, args.author_note)
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    print(f"PASS: {report['endpoint_count']} endpoints, output {args.output}")


if __name__ == "__main__":
    main()

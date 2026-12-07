#!/usr/bin/env python3
"""Exact comparison of a reviewed new height shift against frozen certificates.

This is not a fresh Farey search or a re-execution of either full descent run.
It checks that replacing b=12/5 by b=391/125 improves all sharp-height rows,
and determines whether the old first-failing rows become successful.
"""
import argparse
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def log_bounds(n, terms=192):
    t = F(n - 1, n + 1)
    low = sum((2*t**(2*j+1)/F(2*j+1) for j in range(terms)), F(0))
    error = 2*t**(2*terms+1)/((2*terms+1)*(1-t*t))
    return low, low+error


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certificate', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    old = json.loads(args.certificate.read_text(encoding='utf-8'))
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    lam = F(125573666586150569315490533899, 2**96)
    require(lam > u3/l2 > l3/u2 > 1, 'certified lambda upper bound')
    require(2**65 * 59049**8 > 3**41 * 59086**8, '25/8 exact shift')
    require(2**1016 * 531441**125 > 3**641 * 531478**125, '391/125 exact shift')
    b = F(391, 125)
    names = ('local_certificate', 'first_local_method_failure',
             'external_certificate', 'first_external_method_failure')
    results = {}
    for name in names:
        cert = old[name]
        P, N = cert['P'], cert['verified_N']
        require(N >= 1024 and P > 1, 'height domain')
        require(F(cert['shift_b']) == F(12, 5), 'old shift')
        C = sum((lam**j for j in range(P)), F(0))
        gain = (b-F(12, 5))*(1-F(P)/C)
        require(gain > 0, 'positive gain after enlarging complete left side')
        rows = []
        all_pass = True
        for row in cert['record_intervals']:
            if row['witness'] == 'verified_height':
                continue
            require(row['witness'] == 'sharp_exponential_height', 'known witness')
            Q = row['minimum_pair'][1]
            lo = b+((2-lam)*Q-(b-1)*P-F(2*P,N-2)/l2)/C
            hi = b+((2-lam)*Q-(b-1)*P-F(2*P,N-2)/u2)/C
            require(lo < hi, 'exact logarithm enclosure')
            require(lo > F(row['log2_height_strict_lower']), 'improvement over old witness')
            if lo >= row['bits']:
                passed = True
            else:
                require(hi < row['bits'], 'unambiguous failure of this bound')
                passed = False
                all_pass = False
            rows.append({'pair': row['minimum_pair'], 'required_bits': row['bits'],
                         'new_lower_approx': float(lo), 'passes': passed})
        results[name] = {'P': P, 'N': N, 'all_sharp_rows_pass': all_pass,
                         'gain_approx': float(gain), 'rows': rows}
    require(results['local_certificate']['all_sharp_rows_pass'], 'P26 retained')
    require(results['external_certificate']['all_sharp_rows_pass'], 'P81 retained')
    require(not results['first_local_method_failure']['all_sharp_rows_pass'], 'P27 not improved')
    require(not results['first_external_method_failure']['all_sharp_rows_pass'], 'P82 not improved')
    result = {'status': 'PASS', 'new_shift': str(b), 'certificates': results,
              'scope': 'Exact replacement-shift comparison; unchanged general p<=26/81 exclusions',
              'floats_are_display_only': True,
              'certificate_sha256': hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
              'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    with args.output.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps({'status': 'PASS', 'new_shift': str(b),
                      'unchanged_return_bounds': [26, 81],
                      'first_failed_height_values': {
                          name: [row for row in results[name]['rows'] if not row['passes']]
                          for name in names if 'failure' in name}}))


if __name__ == '__main__':
    main()

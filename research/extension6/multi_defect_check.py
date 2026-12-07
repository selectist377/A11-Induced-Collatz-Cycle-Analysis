#!/usr/bin/env python3
"""Exact bounded checks for the fixed-bridge multi-defect working note.

Standard library only. Creates one new JSON file, never overwrites. The
finite endpoint generator uses a monotone integer cursor. Its independent
checker uses Decimal only to propose T, then proves both endpoint inequalities
using direct powers of 2 and 3; no approximate comparison is accepted.
"""
from __future__ import annotations

import argparse
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import sys
import time

if not __debug__:
    raise SystemExit("Refusing optimized Python: assertions must remain enabled.")

FAMILIES = (
    dict(a=0, ell=1, bridge=(2, 2), q=3, d0=5, A=27, b=32, J=7, j=7),
    dict(a=1, ell=2, bridge=(3,), q=3, d0=5, A=27, b=32, J=6, j=1),
    dict(a=2, ell=6, bridge=(2, 5), q=8, d0=13,
         A=6561, b=8192, J=2016, j=7),
)
P0 = 8192
SMALL_P = 10


def val(n, prime):
    if n == 0:
        raise ValueError("valuation of zero not used")
    e = 0
    while n % prime == 0:
        n //= prime
        e += 1
    return e


def ordinary_affine(exponents):
    # n_out = (A*n_in+C)/B, rebuilt using ordinary 3n+1 steps.
    A, B, C = 1, 1, 0
    for e in exponents:
        A, C, B = 3*A, 3*C+B, B*(1 << e)
    return A, B, C


def block_data(f, ts):
    Aprod, Bprod, W, E = 1, 1, 0, 0
    for t in ts:
        Ai, bi, Ji = f['A']*3**t, f['b']*2**t, f['J']*2**t
        Ri = f['J']*f['A']*(3**t-2**t)
        W = Ai*W + Ji*Bprod
        E = Ai*E + Ri*Bprod
        Aprod, Bprod = Aprod*Ai, Bprod*bi
    return Bprod-Aprod, W, E


def compositions(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total+1):
            for rest in compositions(total-first, length-1):
                yield (first,)+rest


def span_choices(ts):
    # Start at each positive defect. Delete the trailing base run.
    p = len(ts)
    for i, t in enumerate(ts):
        if not t:
            continue
        rot = ts[i:]+ts[:i]
        s = max(k for k, x in enumerate(rot) if x)+1
        yield i, rot[:s], p-s


def span_F(A, b, ts):
    # Explicit weighted-sum definition, not the residual recurrence.
    s, T = len(ts), sum(ts)
    prefix = 0
    F = 0
    for i, t in enumerate(ts):
        F += ((3**t-2**t)*b**i*A**(s-1-i)
              *2**prefix*3**(T-prefix-t))
        prefix += t
    return F


def endpoint_direct(f, p, T):
    s = 3*p//4
    delta = (1 << (f['d0']*p+T)) - 3**(f['q']*p+T)
    upper = f['j']*(1 << (f['d0']*(s-1)))*(3**T-(1 << T))
    next_delta = (1 << (f['d0']*p+T+1)) - 3**(f['q']*p+T+1)
    return s, delta, upper, next_delta


def hash_integer(digest, n):
    data = n.to_bytes(max(1, (n.bit_length()+7)//8), 'big')
    digest.update(len(data).to_bytes(4, 'big'))
    digest.update(data)


def finite_endpoints(f):
    A, b, j = f['A'], f['b'], f['j']
    Ap = bp = twot = threet = 1
    T = 0
    bspan, old_power = 1, 0
    digest = hashlib.sha256()
    checked = covered_T = independent = 0
    minimum = None
    failures = []
    with localcontext() as ctx:
        ctx.prec = 60
        eta = (Decimal(b)/Decimal(A)).ln() / (Decimal(3)/2).ln()
        for p in range(1, P0):
            Ap *= A
            bp *= b
            while bp*twot*2 > Ap*threet*3:
                T += 1
                twot *= 2
                threet *= 3
            assert bp*twot > Ap*threet
            assert bp*twot*2 < Ap*threet*3
            assert T < p
            proposal = int(Decimal(p)*eta)
            assert proposal == T
            # Direct integer powers independently certify the proposed endpoint.
            independent_delta = (1 << (f['d0']*p+proposal))-3**(f['q']*p+proposal)
            independent_next = (1 << (f['d0']*p+proposal+1))-3**(f['q']*p+proposal+1)
            assert independent_delta > 0 > independent_next
            independent += 1
            s = 3*p//4
            power = max(0, s-1)
            bspan *= b**(power-old_power)
            old_power = power
            if T == 0:
                continue
            delta = bp*twot-Ap*threet
            upper = j*bspan*(threet-twot)
            ds, dd, du, dn = endpoint_direct(f, p, proposal)
            assert (ds, dd, du) == (s, delta, upper)
            assert dn < 0
            assert independent_delta == delta
            checked += 1
            covered_T += T
            if delta <= upper:
                failures.append(dict(p=p, T=T, s=s))
            ratio = Fraction(delta, upper)
            if minimum is None or ratio < minimum[0]:
                minimum = ratio, p, T, s
            for n in (p, T, s, delta, upper):
                hash_integer(digest, n)
    assert not failures, failures
    ratio, p, T, s = minimum
    return dict(a=f['a'], checked_nonempty_endpoints=checked,
                independently_certified_p=independent,
                covered_positive_T_values=covered_T,
                first_p=2 if f['a']==2 else 3, last_p=P0-1,
                strict_size_failures=failures,
                minimum_delta_over_upper=dict(value=str(ratio), p=p, T=T, s=s),
                endpoint_sha256=digest.hexdigest())


def tail_certificate():
    mu = Fraction(5, 8)
    h0 = Fraction(337, 25)
    margin = mu*P0-28*h0*h0
    derivative = 56*h0/P0
    assert margin == Fraction(20068, 625) > 0
    assert derivative == Fraction(2359, 25600) < mu
    assert h0 == 4+13*Fraction(7, 10)+Fraction(19, 50)
    assert h0 > 10
    mus = [f['q']*Fraction(13,12)-Fraction(3,4)*f['d0']*Fraction(7,10)
           for f in FAMILIES]
    assert mus == [Fraction(5,8), Fraction(5,8), Fraction(221,120)]
    assert min(mus) >= mu
    # Elementary proofs of the logarithm bounds used in the note.
    log3_lower = 2*(Fraction(1,2)+Fraction(1,2)**3/3)
    log2_upper = 2*(Fraction(1,3)+Fraction(1,3)**3/3) + Fraction(1,540)
    assert log3_lower == Fraction(13,12)
    assert log2_upper < Fraction(7,10)
    assert 1+2+Fraction(2**2,2)+Fraction(2**3,6) > 6
    for f in FAMILIES:
        assert f['j'] < f['b']
        assert f['A'] < f['b'] and 2*f['b'] < 3*f['A']
        assert f['d0'] < 3*f['q']
    return dict(p0=P0, span_fraction='3/4', log_gap_slope=str(mu),
                h0=str(h0), endpoint_margin=str(margin),
                derivative_upper=str(derivative), family_mu_lower_bounds=list(map(str,mus)),
                log3_lower=str(log3_lower), log2_upper=str(log2_upper),
                conclusion='All p>=8192 with s<=floor(3p/4) are excluded.')


def check_small_words(f):
    counts = Counter()
    examples = []
    h, A, b, J, j = f['b']-f['A'], f['A'], f['b'], f['J'], f['j']
    raw_A, raw_b, raw_C = ordinary_affine((1,)*f['ell']+f['bridge'])
    assert (raw_A, raw_b, (raw_C+raw_b-raw_A)//4) == (A,b,J)
    assert (raw_C+raw_b-raw_A)%4 == 0
    for p in range(1, SMALL_P+1):
        for T in range(p):
            Delta = b**p*2**T-A**p*3**T
            if Delta <= 0:
                continue
            for ts in compositions(T,p):
                delta, W, E = block_data(f,ts)
                assert delta == Delta
                assert h*W == J*delta+E
                d = delta//gcd(delta,W)
                assert d//gcd(d,h) == delta//gcd(delta,E)
                counts['words'] += 1
                counts['ordinary_steps_reconstructed'] += f['q']*p+T
                exps = tuple(e for t in ts for e in ((1,)*(f['ell']+t)+f['bridge']))
                oa, ob, oc = ordinary_affine(exps)
                assert ob-oa == delta and oc+delta == 4*W
                assert delta//gcd(delta,oc) == d
                # Check every rotation using an independently reconstructed numerator.
                for i in range(p):
                    rt = ts[i:]+ts[:i]
                    rd, rw, re = block_data(f,rt)
                    assert rd == delta and gcd(delta,rw) == gcd(delta,W)
                    assert h*rw == J*delta+re
                    counts['rotations'] += 1
                for prime in ((5,) if f['a'] < 2 else (7,233)):
                    r = 2*pow(3,-1,prime)%prime
                    prefix, sigma = 0, 0
                    for t in ts:
                        prefix += t
                        sigma += pow(r,prefix,prime)
                    assert W%prime == J*pow(A,p-1,prime)*pow(3,T,prime)*sigma%prime
                    assert delta%prime == pow(A,p,prime)*(pow(2,T,prime)-pow(3,T,prime))%prime
                    if f['a'] < 2 and T%2==0 and sigma%5:
                        assert W%5 and delta%5==0 and d%5==0
                        counts['excluded_by_signed_mod5'] += 1
                if T == 0:
                    assert d == h//gcd(h,J) > 1
                    counts['all_base_words'] += 1
                    continue
                counts['nonzero_defect_words'] += 1
                best_span = p
                for start, span, r in span_choices(ts):
                    s = len(span)
                    best_span = min(best_span,s)
                    F = span_F(A,b,span)
                    assert F > 0 and gcd(F,6) == 1
                    assert F <= b**(s-1)*(3**T-2**T)
                    cd, cw, ce = block_data(f,(0,)*r+span)
                    assert cd == delta and ce == b**r*J*A*F
                    assert gcd(delta,ce) == gcd(delta,j*F)
                    assert d//gcd(d,h) == delta//gcd(delta,j*F)
                    counts['span_identity_checks'] += 1
                if best_span <= 3*p//4:
                    counts['covered_by_span_theorem'] += 1
                    assert delta > j*b**(best_span-1)*(3**T-2**T)
                if sum(t>0 for t in ts) <= 2:
                    assert best_span <= 3*p//4
                    counts['at_most_two_defects'] += 1
                if E%delta == 0:
                    examples.append(dict(ts=list(ts), denominator=str(d)))
                assert d > 1
    counts['integral_cycles'] = 0
    return dict(a=f['a'], p_max=SMALL_P, counts=dict(counts),
                nonzero_defect_residual_divisibility_survivors=examples)


def replay(f, ts):
    delta,W,E = block_data(f,ts)
    assert delta > 0
    d = delta//gcd(delta,W)
    n = Fraction(4*W-delta,delta)
    initial = n
    steps = 0
    for t in ts:
        y = (n+1)/4
        assert val(y.numerator,3)-val(y.denominator,3) == f['a']
        assert val(y.numerator,2)-val(y.denominator,2) == f['ell']+t-1
        for exponent in (1,)*(f['ell']+t)+f['bridge']:
            z = 3*n+1
            assert val(z.numerator,2)-val(z.denominator,2) == exponent
            n = z/(1 << exponent)
            assert n > 0 and n.numerator%2 and n.denominator%2
            assert n.denominator == d
            steps += 1
    assert n == initial
    return dict(a=f['a'], p=len(ts), T=sum(ts), ordinary_steps=steps,
                common_denominator_bits=d.bit_length(), closed=True)


def spread_obstruction():
    # Fixed bounded witness, discovered in a scan stopped at p=284.
    # All cyclic defect starts are checked after deleting every possible base run,
    # cancelling all 2,3 units and also the j factor when it is invertible.
    f = FAMILIES[0]
    p,T = 284,119
    ts = tuple((i+1)*T//p-i*T//p for i in range(p))
    assert gcd(p,T)==1  # forces primitivity of this binary word
    delta,W,E = block_data(f,ts)
    assert delta > 0 and gcd(delta,f['j']) == 1
    minima = []
    for start,span,r in span_choices(ts):
        F=span_F(f['A'],f['b'],span)
        assert F >= delta
        assert F%delta != 0
        minima.append((F,len(span),start,r))
    F,s,start,r = min(minima)
    assert (s,start,r)==(282,105,2)
    return dict(a=0, p=p,T=T,
                word_rule='t_i=floor((i+1)*119/284)-floor(i*119/284), 0<=i<284',
                primitive=True, number_of_defect_start_rotations=len(minima),
                minimum_span_residual=dict(start=start,s=s,zero_run=r,
                    F=str(F),Delta=str(delta),ratio=str(Fraction(F,delta)),
                    remainder=str(F%delta)),
                gcd_Delta_j=gcd(delta,f['j']),
                common_denominator=str(delta//gcd(delta,W)),
                conclusion='Every fully unit-cancelled span residual exceeds Delta; all fail divisibility.')


def negative_tests():
    def valid_endpoint(record):
        f,p,T,s,D,U=record
        ds,dd,du,dn=endpoint_direct(f,p,T)
        return s==ds and D==dd and U==du and D>U>0 and dn<0
    f=FAMILIES[0]
    s,D,U,_=endpoint_direct(f,5,2)
    good=(f,5,2,s,D,U)
    assert valid_endpoint(good)
    corruptions=[(f,5,3,s,D,U),(f,5,2,s+1,D,U),
                 (f,5,2,s,D+1,U),(f,5,2,s,D,U+1)]
    assert all(not valid_endpoint(row) for row in corruptions)
    f=FAMILIES[2]
    ts=(0,1,0,1)
    D,W,E=block_data(f,ts)
    assert (f['b']-f['A'])*W==f['J']*D+E
    assert (f['b']-f['A'])*(W+1)!=f['J']*D+E
    return dict(rejected=['wrong_endpoint_T','wrong_span_cap','wrong_Delta',
                          'wrong_size_bound','wrong_closure_numerator'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,
                        default=Path(__file__).with_suffix('.json'))
    args=parser.parse_args()
    if args.output.exists():
        raise SystemExit(f'Refusing to overwrite {args.output}')
    started=time.monotonic()
    result=dict(status='PASS',scope='Research working checks; no global Collatz claim',
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                tail=tail_certificate(),finite_endpoints=[],small_exhaustive=[])
    for f in FAMILIES:
        summary=finite_endpoints(f)
        result['finite_endpoints'].append(summary)
        print('Endpoint PASS',f['a'],summary['checked_nonempty_endpoints'],
              summary['minimum_delta_over_upper'],flush=True)
    for f in FAMILIES:
        summary=check_small_words(f)
        result['small_exhaustive'].append(summary)
        print('Small exhaustive PASS',f['a'],summary['counts'],flush=True)
    result['spread_obstruction']=spread_obstruction()
    result['ordinary_replays']=[]
    for f in FAMILIES:
        for ts in ((0,),(0,0,1),(1,0,1,0,0),(1,1,0,0,0),(1,0,1,0,1,0,0,1,0,1,0,0)):
            if block_data(f,ts)[0]>0:
                result['ordinary_replays'].append(replay(f,ts))
    result['ordinary_replays'].append(replay(FAMILIES[0],
        tuple((i+1)*119//284-i*119//284 for i in range(284))))
    result['negative_tests']=negative_tests()
    result['elapsed_seconds']=round(time.monotonic()-started,3)
    with args.output.open('x',encoding='utf-8') as out:
        json.dump(result,out,ensure_ascii=False,indent=2)
        out.write('\n')
    print('PASS output',args.output,'seconds',result['elapsed_seconds'],flush=True)


if __name__=='__main__':
    main()

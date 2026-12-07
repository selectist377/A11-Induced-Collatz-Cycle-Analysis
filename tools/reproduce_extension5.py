#!/usr/bin/env python3
"""Reproduce the six-check publication suite in a fresh directory.

Python >=3.9, standard library. The six computations cover finite certificates
and arithmetic checks; they do not rerun the historical 2^32/A3 computations
or formalize the analytic infinite-tail proofs. Existing outputs are refused.
"""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination', type=Path,
                        default=ROOT / '.work' / 'extension5-reproduction')
    parser.add_argument('--evidence-root', type=Path,
                        default=ROOT / '.work' / 'evidence' / 'a11-cycle-study-20261205')
    parser.add_argument('--report', type=Path, required=True)
    args = parser.parse_args()
    require(__debug__, 'Run without -O: the underlying checkers require assertions.')
    source = ROOT / 'research' / 'extension5'
    destination = args.destination.resolve()
    report = args.report.resolve()
    require(not destination.exists(), 'Choose a fresh destination.')
    require(not report.exists(), 'Choose a fresh report filename.')
    old_height = args.evidence_root.resolve() / 'extension4' / 'sharp_laurent_records32_results.json'
    require(old_height.is_file(), 'First run tools/unpack_evidence.py.')
    destination.mkdir(parents=True)
    filenames = ('adaptive_one_defect.py', 'adaptive_independent_check.py',
                 'descent_checks.py', 'descent_review_adaptive.py',
                 'adaptive_review_descent_check.py', 'review_height_shift.py',
                 'descent_potential.md')
    for name in filenames:
        shutil.copyfile(source / name, destination / name)
    runs = [
        ('adaptive_one_defect.py', ['--output', 'adaptive_new.json'], 'adaptive_new.json'),
        ('adaptive_independent_check.py', ['--certificate', 'adaptive_new.json',
                                         '--output', 'adaptive_audit_new.json'], 'adaptive_audit_new.json'),
        ('descent_checks.py', ['--limit', '1000000', '--families', '32',
                              '--output', 'descent_checks_results.json'], 'descent_checks_results.json'),
        ('descent_review_adaptive.py', ['--certificate', 'adaptive_new.json',
                                       '--output', 'descent_third_new.json'], 'descent_third_new.json'),
        ('adaptive_review_descent_check.py', [], 'adaptive_review_descent_results.json'),
        ('review_height_shift.py', ['--certificate', str(old_height),
                                   '--output', 'height_new.json'], 'height_new.json'),
    ]
    records = []
    for script, options, output in runs:
        command = [sys.executable, '-B', script] + options
        start = time.monotonic()
        process = subprocess.run(command, cwd=destination, capture_output=True, text=True)
        elapsed = time.monotonic() - start
        (destination / (script + '.log')).write_text(
            process.stdout + process.stderr, encoding='utf-8')
        print(json.dumps({'script': script, 'returncode': process.returncode,
                          'elapsed_seconds': elapsed}), flush=True)
        require(process.returncode == 0, 'Check failed: ' + script + '\n' + process.stderr)
        data = json.loads((destination / output).read_text(encoding='utf-8'))
        require(data['status'] == 'PASS', 'Missing PASS from ' + script)
        records.append({'command': command, 'working_directory': str(destination),
                        'returncode': process.returncode, 'elapsed_seconds': elapsed,
                        'output': output, 'output_sha256': digest(destination / output),
                        'source_sha256': digest(destination / script)})

    generated = json.loads((destination / 'adaptive_new.json').read_text())
    stored = json.loads((source / 'adaptive_results_v2.json').read_text())
    require(generated == stored, 'Regenerated one-exception certificate differs.')
    generated_audit = json.loads((destination / 'adaptive_audit_new.json').read_text())
    stored_audit = json.loads((source / 'adaptive_audit_v2.json').read_text())
    require(generated_audit == stored_audit, 'Regenerated independent audit differs.')
    descent = json.loads((destination / 'descent_checks_results.json').read_text())
    original_descent = json.loads((source / 'descent_checks_results.json').read_text())
    for name in ('counts', 'finite_special_returns', 'special_family', 'nonspecial_sharp_family',
                 'small_odd_h_modular_survivors', 'rational_shift_certificates'):
        require(descent[name] == original_descent[name], 'Descent mismatch: ' + name)
    height = json.loads((destination / 'height_new.json').read_text())
    stored_height = json.loads((source / 'review_height_shift_results.json').read_text())
    require(height == stored_height, 'Height comparison differs.')
    result = {'status': 'PASS', 'python': platform.python_version(),
              'scope': 'Six short finite-certificate checks; no historical large-run reexecution',
              'inputs': {name: digest(source / name) for name in filenames},
              'historical_height_certificate_sha256': digest(old_height),
              'runs': records,
              'saved_results_comparison': 'PASS',
              'finite_endpoint_count': generated['finite_endpoint_count'],
              'admissible_pairs_covered': sum(f['admissible_pairs_covered'] for f in generated['families']),
              'ordinary_replay_steps': generated_audit['replay_ordinary_steps'],
              'descent_counts': descent['counts'],
              'source_sha256': digest(Path(__file__)),
              'proof_note_hash_scope': 'The copied publication note, including its source-link header',
              'limitations': ['Analytic proofs remain human mathematics',
                              'No new Farey search', 'No Lean compilation in this script']}
    report.parent.mkdir(parents=True, exist_ok=True)
    with report.open('x', encoding='utf-8') as stream:
        json.dump(result, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    print(json.dumps({'status': 'PASS', 'report': str(report), 'checks': len(records)}))


if __name__ == '__main__':
    main()

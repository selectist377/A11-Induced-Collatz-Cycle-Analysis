#!/usr/bin/env python3
"""Reproduce the extension-six certificates in a fresh destination.

Python >=3.9, standard library only. Runs the author and independent multi-defect
checkers from byte-identical copies, compares every stable result with the saved
certificates, and runs the publication rho checker in place with --check in both
normal and -O modes. Does not rewrite research, paper, or publication inputs.

The copied directory layout preserves the independent checker's frozen-input
lookup without editing its source. Analytic infinite tails remain mathematical
proofs, not something this runner independently formalizes. It does not rerun
historical verified-height computations or prove unrestricted integer closure.
"""

import argparse
import copy
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys
import time


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'research' / 'extension6'
AUTHOR_SOURCE = 'multi_defect_check.py'
AUTHOR_SAVED = 'multi_defect_check.json'
AUTHOR_NOTE = 'multi_defect_note_original.txt'
COPIED_AUTHOR_NOTE = 'multi_defect_note.md'
REVIEW_SOURCE = 'multi_defect_independent_check.py'
REVIEW_SAVED = 'multi_defect_independent_audit.json'
RHO_SOURCE = 'rho_scaling_check.py'
RHO_SAVED = 'rho_scaling_check.json'
RHO_NOTE = 'rho_scaling_note.md'
FROZEN_RELATIVE = Path('research/extension5/adaptive_proof_note.md')
INPUT_NAMES = (AUTHOR_SOURCE, AUTHOR_SAVED, AUTHOR_NOTE, REVIEW_SOURCE,
               REVIEW_SAVED, RHO_SOURCE, RHO_SAVED, RHO_NOTE)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def object_digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(',', ':'),
                         ensure_ascii=False, allow_nan=False).encode('utf-8')
    return hashlib.sha256(encoded).hexdigest()


def load_json(path):
    with path.open(encoding='utf-8') as handle:
        data = json.load(handle)
    require(isinstance(data, dict), 'Expected JSON object: ' + str(path))
    return data


def new_path(path, label):
    # exists() alone would silently permit a dangling symlink.
    require(not path.exists() and not path.is_symlink(),
            'Choose a fresh ' + label + ': ' + str(path))


def stable_author(data):
    stable = copy.deepcopy(data)
    require('elapsed_seconds' in stable, 'Author report lacks elapsed_seconds')
    stable.pop('elapsed_seconds')
    return stable


def stable_review(data):
    stable = copy.deepcopy(data)
    for key in ('elapsed_seconds', 'python_version'):
        require(key in stable, 'Independent report lacks ' + key)
        stable.pop(key)
    # Content digests remain checked. Only the physical paths are relocated.
    for frozen in stable['frozen_inputs']:
        frozen['path'] = FROZEN_RELATIVE.as_posix()
    snapshots = stable['author_comparison']['snapshots']
    for key in ('author_json', 'author_source', 'author_note'):
        snapshots[key]['path'] = key
    # The author JSON includes elapsed_seconds, so its raw SHA necessarily
    # changes. Both raw bindings are validated separately before normalization;
    # the complete author object with only elapsed_seconds removed must match.
    snapshots['author_json']['sha256'] = 'VALIDATED_RUNTIME_DEPENDENT_AUTHOR_JSON'
    return stable


def verify_bindings(author, review, author_json, author_source,
                    author_note, review_source, frozen_note):
    require(author.get('status') == 'PASS', 'Author result does not say PASS')
    require(review.get('status') == 'PASS', 'Independent result does not say PASS')
    require(author['source_sha256'] == digest(author_source),
            'Author certificate source digest differs')
    require(review['source_sha256'] == digest(review_source),
            'Independent certificate source digest differs; stage the final matching audit')
    require(review['source_file'] == REVIEW_SOURCE, 'Unexpected independent source filename')
    frozen = review['frozen_inputs']
    require(len(frozen) == 1 and isinstance(frozen[0], dict),
            'Expected exactly the extension5 frozen proof input')
    require(Path(frozen[0]['path']).name == FROZEN_RELATIVE.name,
            'Unexpected frozen input filename')
    require(frozen[0]['sha256'] == digest(frozen_note),
            'Frozen extension5 proof content differs')
    comparison = review['author_comparison']
    require(comparison['status'] == 'PASS', 'Saved author comparison did not pass')
    snapshots = comparison['snapshots']
    for key, path in (('author_json', author_json), ('author_source', author_source),
                      ('author_note', author_note)):
        require(snapshots[key]['sha256'] == digest(path),
                'Independent comparison snapshot digest differs: ' + key)
    require(comparison['author_checker_imported_or_executed'] is False,
            'Independent comparison imported or executed the author checker')


def verify_endpoint_agreement(author, review):
    arows = author['finite_endpoints']
    rrows = review['finite_results']
    require(len(arows) == len(rrows) == 3, 'Expected exactly three endpoint families')
    by_a = {row['a']: row for row in arows}
    require(set(by_a) == {0, 1, 2}, 'Author family labels differ')
    seen = set()
    records = []
    for row in rrows:
        a = row['template']['a']
        require(a not in seen and a in by_a, 'Independent family labels differ')
        seen.add(a)
        other = by_a[a]
        require(row['endpoint_count'] == other['checked_nonempty_endpoints'],
                'Endpoint count mismatch for a=' + str(a))
        require(row['covered_positive_p_T_pairs'] == other['covered_positive_T_values'],
                'Covered (p,T) count mismatch for a=' + str(a))
        require(row['author_format_endpoint_sha256'] == other['endpoint_sha256'],
                'Full ordered endpoint-stream digest mismatch for a=' + str(a))
        require(row['magnitude_failures'] == other['strict_size_failures'] == [],
                'One or more finite endpoint inequalities failed')
        minimum = row['minimum_delta_over_bound']
        saved_minimum = other['minimum_delta_over_upper']
        require(all(minimum[k] == saved_minimum[k] for k in ('p', 'T', 's')),
                'Minimum endpoint location mismatch')
        # The saved author prints Fraction canonically, including integers.
        require(str(Fraction(minimum['numerator'], minimum['denominator']))
                == saved_minimum['value'], 'Exact minimum endpoint ratio mismatch')
        require(len(row['T_max_sequence_from_p2']) == 8190,
                'Incomplete independent T_max sequence')
        require(other['independently_certified_p'] == 8191,
                'Incomplete direct-power author endpoint certifications')
        records.append({'a': a, 'endpoint_count': row['endpoint_count'],
                        'covered_positive_p_T_pairs': row['covered_positive_p_T_pairs'],
                        'author_format_endpoint_sha256': row['author_format_endpoint_sha256'],
                        'independent_endpoint_stream_sha256': row['endpoint_stream_sha256'],
                        'T_max_sequence_sha256': object_digest(row['T_max_sequence_from_p2']),
                        'minimum_delta_over_upper': saved_minimum})
    require(review['endpoint_count'] == 24568 == sum(r['endpoint_count'] for r in records),
            'Unexpected full endpoint total')
    require(review['covered_positive_p_T_pairs'] == 46475110
            == sum(r['covered_positive_p_T_pairs'] for r in records),
            'Unexpected full monotonic-coverage total')
    return records


def copy_exact(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as handle:
        handle.write(source.read_bytes())
    require(target.read_bytes() == source.read_bytes(),
            'Source copy is not byte-identical: ' + str(source))
    return {'source': str(source), 'copy': str(target),
            'sha256': digest(target), 'byte_identical': True}


def run_check(label, command, cwd, destination, runs):
    print('Running ' + label, flush=True)
    started = time.monotonic()
    completed = subprocess.run(command, cwd=str(cwd), capture_output=True,
                               text=True, encoding='utf-8', errors='replace')
    elapsed = time.monotonic() - started
    log_path = destination / (label + '.log')
    with log_path.open('x', encoding='utf-8') as handle:
        handle.write('STDOUT\n' + completed.stdout + '\nSTDERR\n' + completed.stderr)
    record = {'label': label, 'command': command, 'working_directory': str(cwd),
              'returncode': completed.returncode, 'elapsed_seconds': elapsed,
              'log': str(log_path), 'log_sha256': digest(log_path)}
    runs.append(record)
    require(completed.returncode == 0,
            label + ' failed; see ' + str(log_path) + '\n' + completed.stderr[-4000:])
    print('PASS ' + label, flush=True)


def verify_rho_bindings(rho, input_hashes):
    require(rho.get('status') == 'all exact-rational checks passed',
            'Saved rho certificate does not say all checks passed')
    for relative, expected in rho['input_sha256'].items():
        path = (ROOT / relative).resolve()
        require(path in input_hashes, 'Unexpected rho live input: ' + relative)
        require(expected == input_hashes[path], 'Rho live-input digest differs: ' + relative)
    payload = copy.deepcopy(rho)
    expected = payload.pop('payload_sha256_without_this_field')
    require(object_digest(payload) == expected, 'Rho payload object digest differs')


def reproduce(args):
    require(sys.version_info >= (3, 9), 'Python 3.9 or later is required')
    require(__debug__, 'Run this helper without -O; the author checker requires assertions')
    destination_input = args.destination.expanduser()
    report_input = args.report.expanduser()
    new_path(destination_input, 'destination directory')
    new_path(report_input, 'report filename')
    destination = destination_input.resolve()
    report_path = report_input.resolve()
    new_path(destination, 'destination directory')
    new_path(report_path, 'report filename')
    require(report_path != destination, 'Report must be a file, not the destination directory')
    require(report_path not in destination.parents, 'Report cannot be a destination ancestor')
    paths = [(SOURCE / name).resolve() for name in INPUT_NAMES]
    frozen_note = (ROOT / FROZEN_RELATIVE).resolve()
    paths.append(frozen_note)
    for path in paths:
        require(path.is_file(), 'Missing publication input: ' + str(path))
        require(path != destination and destination not in path.parents,
                'Destination cannot contain publication input files')
    input_hashes = {path: digest(path) for path in paths}
    saved_author = load_json(SOURCE / AUTHOR_SAVED)
    saved_review = load_json(SOURCE / REVIEW_SAVED)
    saved_rho = load_json(SOURCE / RHO_SAVED)
    verify_bindings(saved_author, saved_review, SOURCE / AUTHOR_SAVED,
                    SOURCE / AUTHOR_SOURCE, SOURCE / AUTHOR_NOTE,
                    SOURCE / REVIEW_SOURCE, frozen_note)
    saved_endpoints = verify_endpoint_agreement(saved_author, saved_review)
    verify_rho_bindings(saved_rho, input_hashes)
    destination.mkdir(parents=True, exist_ok=False)
    result = {'schema': 'a11-extension6-reproduction-v1', 'status': 'RUNNING',
              'python_version': platform.python_version(),
              'runner_source_sha256': digest(Path(__file__).resolve()),
              'repository': str(ROOT), 'destination': str(destination),
              'inputs': {str(p.relative_to(ROOT)): h for p, h in input_hashes.items()},
              'copies': [], 'runs': [],
              'normalization': {
                  'author': ['top-level elapsed_seconds'],
                  'independent': ['top-level elapsed_seconds and python_version',
                      'frozen-input and snapshot paths after separate content-hash verification',
                      'author JSON raw hash after checking its actual file binding and full stable object'],
                  'rho': 'No normalization; --check compares regenerated JSON bytes exactly.'},
              'limitations': ['Does not formalize the analytic infinite-tail proofs',
                              'Does not rerun historical verified-height computations',
                              'Does not establish unrestricted integer closure']}
    failure = None
    try:
        # This exact relative layout is used by the unmodified independent
        # checker to locate its one pinned extension5 note via parents[2].
        work = destination / 'a11-cycle-study-20261205' / 'extension6'
        copied_frozen = destination / 'A11-Induced-Collatz-Cycle-Analysis' / FROZEN_RELATIVE
        for name in (AUTHOR_SOURCE, REVIEW_SOURCE):
            result['copies'].append(copy_exact(SOURCE / name, work / name))
        result['copies'].append(copy_exact(SOURCE / AUTHOR_NOTE, work / COPIED_AUTHOR_NOTE))
        result['copies'].append(copy_exact(frozen_note, copied_frozen))
        author_output = work / 'multi_defect_fresh.json'
        review_output = work / 'multi_defect_independent_fresh.json'
        run_check('author', [sys.executable, '-B', str(work / AUTHOR_SOURCE),
                  '--output', str(author_output)], work, destination, result['runs'])
        run_check('independent', [sys.executable, '-B', str(work / REVIEW_SOURCE),
                  '--output', str(review_output), '--author-json', str(author_output),
                  '--author-source', str(work / AUTHOR_SOURCE),
                  '--author-note', str(work / COPIED_AUTHOR_NOTE)],
                  work, destination, result['runs'])
        generated_author = load_json(author_output)
        generated_review = load_json(review_output)
        verify_bindings(generated_author, generated_review, author_output,
                        work / AUTHOR_SOURCE, work / COPIED_AUTHOR_NOTE,
                        work / REVIEW_SOURCE, copied_frozen)
        fresh_endpoints = verify_endpoint_agreement(generated_author, generated_review)
        require(fresh_endpoints == saved_endpoints,
                'Regenerated endpoint summary or complete-stream hashes differ')
        for label, saved, fresh, normalize in (
                ('author', saved_author, generated_author, stable_author),
                ('independent', saved_review, generated_review, stable_review)):
            lhs, rhs = normalize(saved), normalize(fresh)
            require(lhs == rhs, label + ': runtime-stable JSON objects differ')
            result[label + '_comparison'] = {
                'status': 'PASS', 'complete_stable_objects_equal': True,
                'saved_stable_object_sha256': object_digest(lhs),
                'generated_stable_object_sha256': object_digest(rhs)}
        result['endpoint_comparisons'] = fresh_endpoints
        result['outputs'] = {
            'author': {'path': str(author_output), 'sha256': digest(author_output)},
            'independent': {'path': str(review_output), 'sha256': digest(review_output)}}
        # The rho script binds its adapted publication note by repository path.
        # --check reads only; both normal and optimized runs must regenerate the
        # exact same saved JSON bytes at their original publication location.
        for label, flags in (('rho-normal', []), ('rho-optimized', ['-O'])):
            command = [sys.executable, '-B'] + flags + [str(SOURCE / RHO_SOURCE), '--check']
            run_check(label, command, ROOT, destination, result['runs'])
        result['rho_comparison'] = {
            'status': 'PASS', 'normal_and_optimized_exact_bytes_match': True,
            'saved_json_sha256': digest(SOURCE / RHO_SAVED),
            'saved_object_sha256': object_digest(saved_rho),
            'payload_sha256_without_this_field': saved_rho['payload_sha256_without_this_field']}
        result['finite_endpoint_count'] = generated_review['endpoint_count']
        result['positive_p_T_pairs_covered'] = generated_review['covered_positive_p_T_pairs']
        result['ordinary_replay_steps'] = sum(r['ordinary_steps'] for r in generated_author['ordinary_replays'])
        result['status'] = 'PASS'
    except Exception as exc:
        failure = exc
        result['status'] = 'FAIL'
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    finally:
        changes = [str(p) for p, h in input_hashes.items()
                   if not p.is_file() or digest(p) != h]
        result['publication_inputs_unchanged'] = not changes
        if changes:
            result['status'] = 'FAIL'
            result['changed_inputs'] = changes
            if failure is None:
                failure = ValueError('Publication inputs changed during reproduction')
                result['error'] = str(failure)
        report_path.parent.mkdir(parents=True, exist_ok=True)
        with report_path.open('x', encoding='utf-8') as handle:
            json.dump(result, handle, indent=2, ensure_ascii=False, allow_nan=False)
            handle.write('\n')
    print(result['status'] + ': report ' + str(report_path), flush=True)
    if failure is not None:
        raise failure


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination', type=Path,
                        default=ROOT / '.work' / 'extension6-reproduction',
                        help='New directory; an existing directory is always refused')
    parser.add_argument('--report', type=Path, required=True,
                        help='New JSON report filename; existing files are always refused')
    args = parser.parse_args()
    try:
        reproduce(args)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print('ERROR: ' + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())

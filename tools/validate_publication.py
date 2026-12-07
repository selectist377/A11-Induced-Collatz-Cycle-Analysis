#!/usr/bin/env python3
"""Read-only publication checks; Python 3.9+, standard library only.

Default: Python 3.9 syntax, local Markdown paths/anchors, literal LaTeX
citations/references, immutable ZIP records and Lean placeholder screening.
--final additionally requires PDF files and a source-bound Lean build record.
This tool neither compiles Lean/LaTeX nor validates mathematical proofs.
--output uses exclusive creation and never overwrites an existing report.
"""
import argparse
import ast
from collections import Counter
from datetime import datetime, timezone
import hashlib
import html
import json
import os
from pathlib import Path, PurePosixPath
import re
import sys
import tokenize
from urllib.parse import unquote, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {'.git', '.work', '.lake', '__pycache__', '.venv', 'venv', 'node_modules'}
PINS = (
    ('A11_extension4_bundle_v2.zip', 'EXTENSION4_PACKAGE_RECORD_v2.json',
     'bc4afcf7d4bdb35ac6db8f57f421c149b963c529526b5c4a178169283ddec8ec', 16057,
     'a11-cycle-study-20261205/EXTENSION4_MANIFEST.json'),
    ('A11_extension5_addendum.zip', 'EXTENSION5_PACKAGE_RECORD.json',
     'f178a38fa8dc1f4f0d643b3236378808b7955e22789dcca88af2fe45c734a92d', 20,
     'a11-cycle-study-20261205/extension5/EXTENSION5_MANIFEST.json'),
    ('A11_extension6_addendum.zip', 'EXTENSION6_PACKAGE_RECORD.json',
     '9a0d0f2ccd3305278e83723aaf8459cb267c46fa094596ce73a8f1422316e026', 14,
     'a11-cycle-study-20261205/extension6/EXTENSION6_MANIFEST.json'),
)
FORBIDDEN_LEAN = {'sorry', 'admit', 'sorryAx', 'axiom', 'axioms', 'constant',
                  'constants', 'mkSorry', 'mkSyntheticSorry', 'admitGoal'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def blank(text):
    return ''.join('\n' if ch == '\n' else ' ' for ch in text)


def line_at(text, position):
    return text.count('\n', 0, position) + 1


def mask_markdown(text, inline=True):
    """Preserve offsets while removing comments, fenced code and TeX math."""
    text = re.sub(r'<!--[\s\S]*?-->', lambda m: blank(m[0]), text)
    lines, fence, result = text.splitlines(keepends=True), None, []
    for line in lines:
        match = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if fence is not None:
            result.append(blank(line))
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence):
                if not line[match.end():].strip():
                    fence = None
        elif match:
            fence = match[1]
            result.append(blank(line))
        else:
            result.append(line)
    text = ''.join(result)
    # Display and inline TeX are not Markdown link syntax.
    for pattern in (r'\\\[[\s\S]*?\\\]', r'\\\([\s\S]*?\\\)',
                    r'(?<!\\)\$\$[\s\S]*?(?<!\\)\$\$',
                    r'(?<![\\$])\$(?!\$)[^\n]*?(?<!\\)\$'):
        text = re.sub(pattern, lambda m: blank(m[0]), text)
    if inline:
        text = re.sub(r'(`+)(?!`)([\s\S]*?)(?<!`)\1(?!`)',
                      lambda m: blank(m[0]), text)
    return text


def balanced(text, start, opening='(', closing=')'):
    """Read one balanced literal group, respecting backslash escapes."""
    depth, i = 1, start + 1
    while i < len(text):
        if text[i] == '\\':
            i += 2
            continue
        if text[i] == opening:
            depth += 1
        elif text[i] == closing:
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
        i += 1
    raise ValueError('Unclosed link destination')


def destination(argument):
    argument = argument.strip()
    if argument.startswith('<'):
        end = argument.find('>')
        require(end >= 0, 'Unclosed angle-bracket link destination')
        return argument[1:end]
    # An optional quoted title follows whitespace; escaped spaces remain valid.
    return re.split(r'(?<!\\)\s', argument, maxsplit=1)[0]


def ref_key(text):
    return ' '.join(text.split()).casefold()


def markdown_links(text):
    """Yield (offset, destination, syntax) for inline/reference/HTML links."""
    masked = mask_markdown(text)
    definitions = {}
    definition_spans = []
    for match in re.finditer(r'^ {0,3}\[([^\]\n]+)\]:[ \t]*(<[^>\n]*>|\S+)',
                             masked, re.MULTILINE):
        definitions[ref_key(match[1])] = destination(match[2])
        definition_spans.append(match.span())
    covered = list(definition_spans)
    for match in re.finditer(r'!?\[((?:\\.|[^\]\\\n])*)\]\(', masked):
        if any(a <= match.start() < b for a, b in covered):
            continue
        try:
            argument, end = balanced(masked, match.end() - 1)
            target = destination(argument)
        except ValueError as exc:
            yield match.start(), str(exc), 'syntax_error'
            continue
        covered.append((match.start(), end))
        yield match.start(), target, 'inline'
    for match in re.finditer(r'!?\[([^\]\n]+)\](?:\[([^\]\n]*)\])?', masked):
        if any(a <= match.start() < b for a, b in covered):
            continue
        label = match[2] if match[2] else match[1]
        key = ref_key(label)
        if key in definitions:
            yield match.start(), definitions[key], 'reference'
        elif match[2] is not None:
            yield match.start(), label, 'undefined_reference'
    for match in re.finditer(r'<[^>]+?\b(?:href|src)\s*=\s*(["\'])(.*?)\1[^>]*>',
                             masked, re.IGNORECASE):
        yield match.start(), html.unescape(match[2]), 'html'
    for match in re.finditer(r'<((?:https?|mailto):[^<>\s]+)>', masked):
        yield match.start(), match[1], 'autolink'


def markdown_anchors(text):
    # Keep inline code's displayed characters in heading slugs.
    clean = mask_markdown(text, inline=False)
    anchors = set(re.findall(r'\b(?:id|name)\s*=\s*["\']([^"\']+)["\']', clean))
    titles = []
    lines = clean.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r'^ {0,3}#{1,6}\s+(.+?)(?:\s+#+\s*)?$', line)
        if match:
            titles.append(match[1])
        elif index and re.match(r'^ {0,3}(?:=+|-+)\s*$', line) and lines[index - 1].strip():
            titles.append(lines[index - 1].strip())
    used = set()
    for title in titles:
        title = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', title)
        title = re.sub(r'<[^>]+>', '', title)
        title = html.unescape(title).strip().lower()
        title = re.sub(r'[^\w\- ]', '', title, flags=re.UNICODE).replace(' ', '-')
        candidate, number = title, 0
        while candidate in used:
            number += 1
            candidate = title + '-' + str(number)
        used.add(candidate)
        anchors.add(candidate)
    return anchors


def strip_tex(text):
    """Remove comments and literal environments without changing line numbers."""
    text = re.sub(r'\\begin\{(verbatim\*?|Verbatim|lstlisting|minted|comment)\}'
                  r'[\s\S]*?\\end\{\1\}', lambda m: blank(m[0]), text)
    text = re.sub(r'\\verb\*?([^A-Za-z\s])[^\n]*?\1', lambda m: blank(m[0]), text)
    chars, i = list(text), 0
    while i < len(text):
        if text[i] == '%':
            j = i - 1
            while j >= 0 and text[j] == '\\':
                j -= 1
            if (i - 1 - j) % 2 == 0:
                end = text.find('\n', i)
                if end == -1:
                    end = len(text)
                chars[i:end] = ' ' * (end - i)
                i = end
                continue
        i += 1
    return ''.join(chars)


def lean_code(text):
    """Lex Lean's nested block comments, line comments and string literals."""
    result, i, depth = [], 0, 0
    while i < len(text):
        if text.startswith('/-', i):
            start, depth = i, 1
            i += 2
            while i < len(text) and depth:
                if text.startswith('/-', i):
                    depth += 1
                    i += 2
                elif text.startswith('-/', i):
                    depth -= 1
                    i += 2
                else:
                    i += 1
            require(depth == 0, 'Unclosed Lean block comment')
            result.append(blank(text[start:i]))
        elif text.startswith('--', i):
            end = text.find('\n', i)
            if end == -1:
                end = len(text)
            result.append(blank(text[i:end]))
            i = end
        elif text[i] == '"' or (text[i] == 'r' and re.match(r'r#+"', text[i:])):
            start = i
            raw = re.match(r'r(#+)"', text[i:]) if text[i] == 'r' else None
            if raw:
                i += raw.end()
                end = text.find('"' + raw[1], i)
                require(end >= 0, 'Unclosed Lean raw string')
                i = end + 1 + len(raw[1])
            else:
                i += 1
                while i < len(text) and text[i] != '"':
                    i += 2 if text[i] == '\\' else 1
                require(i < len(text), 'Unclosed Lean string')
                i += 1
            result.append(blank(text[start:i]))
        else:
            result.append(text[i])
            i += 1
    return ''.join(result)


class Validator:
    def __init__(self, root, final=False, pdfs=(), lean_record=None):
        self.root = root.resolve()
        self.final = final
        self.pdfs = list(pdfs) or [Path('paper/main_en.pdf'), Path('paper/main_zh.pdf')]
        self.lean_record = lean_record or Path('verification/lean_build.json')
        self.issues = []
        self.checks = {}
        self.inputs = {}
        self.cache = {}
        self.files = []
        for current, directories, names in os.walk(self.root):
            directories[:] = sorted(d for d in directories if d not in EXCLUDED)
            for name in sorted(names):
                self.files.append(Path(current) / name)

    def relative(self, path):
        try:
            return str(Path(path).resolve().relative_to(self.root))
        except ValueError:
            return str(path)

    def inside(self, path):
        try:
            path.resolve().relative_to(self.root)
            return True
        except ValueError:
            return False

    def path(self, name):
        path = Path(name)
        return path if path.is_absolute() else self.root / path

    def issue(self, check, message, path=None, line=None, severity='error'):
        item = {'check': check, 'severity': severity, 'message': message}
        if path is not None:
            item['path'] = self.relative(path)
        if line is not None:
            item['line'] = line
        self.issues.append(item)

    def text(self, path):
        path = path.resolve()
        if path not in self.cache:
            require(self.inside(path), 'Input is outside publication repository: ' + str(path))
            data = path.read_bytes()
            self.inputs[self.relative(path)] = sha_bytes(data)
            self.cache[path] = data.decode('utf-8-sig')
        return self.cache[path]

    def finish(self, name, **details):
        failed = any(i['check'] == name and i['severity'] == 'error' for i in self.issues)
        self.checks[name] = dict(status='FAIL' if failed else 'PASS', **details)

    def python(self):
        paths = [p for p in self.files if p.suffix == '.py']
        for path in paths:
            try:
                # Honor PEP 263 coding cookies while binding the exact bytes.
                data = path.read_bytes()
                self.inputs[self.relative(path)] = sha_bytes(data)
                with tokenize.open(path) as stream:
                    ast.parse(stream.read(), filename=self.relative(path), feature_version=(3, 9))
            except (SyntaxError, UnicodeError, OSError) as exc:
                self.issue('python_ast39', str(exc), path, getattr(exc, 'lineno', None))
        self.finish('python_ast39', files_checked=len(paths), feature_version=[3, 9],
                    runtime_or_api_compatibility_verified=False)

    def markdown(self):
        stats = Counter()
        deferred = {self.path(p).resolve() for p in self.pdfs + [self.lean_record]}
        for path in [p for p in self.files if p.suffix.lower() == '.md']:
            text = self.text(path)
            stats['files_checked'] += 1
            for offset, target, syntax in markdown_links(text):
                line = line_at(text, offset)
                if syntax in {'syntax_error', 'undefined_reference'}:
                    self.issue('markdown_links', syntax + ': ' + target, path, line)
                    continue
                target = re.sub(r'\\([ !"#$%&\'()*+,\-./:;<=>?@\[\]^_`{|}~])', r'\1',
                                html.unescape(target))
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    if parsed.scheme == 'file':
                        self.issue('markdown_links', 'Nonportable file URL: ' + target, path, line)
                    else:
                        stats['external_links_not_fetched'] += 1
                    continue
                target_path = unquote(parsed.path)
                if Path(target_path).is_absolute() or re.match(r'^[A-Za-z]:', target_path):
                    self.issue('markdown_links', 'Nonportable absolute path: ' + target, path, line)
                    continue
                resolved = (path.parent / target_path).resolve() if target_path else path.resolve()
                if not self.inside(resolved):
                    self.issue('markdown_links', 'Path escapes published repository: ' + target, path, line)
                    continue
                stats['local_paths_checked'] += 1
                if not resolved.exists():
                    if not self.final and resolved in deferred:
                        self.issue('markdown_links', 'Awaiting final artifact: ' + target,
                                   path, line, 'pending')
                        stats['deferred_final_artifacts'] += 1
                    else:
                        self.issue('markdown_links', 'Missing local target: ' + target, path, line)
                    continue
                if not parsed.fragment:
                    continue
                fragment = unquote(parsed.fragment)
                line_match = re.fullmatch(r'L([1-9][0-9]*)(?:-L([1-9][0-9]*))?', fragment)
                if line_match and resolved.is_file():
                    first = int(line_match[1])
                    last = int(line_match[2] or line_match[1])
                    try:
                        length = len(self.text(resolved).splitlines())
                        require(first <= last <= length, 'Line anchor out of range: ' + target)
                    except (UnicodeError, ValueError) as exc:
                        self.issue('markdown_links', str(exc), path, line)
                    stats['line_anchors_checked'] += 1
                else:
                    if resolved.is_dir():
                        candidates = [resolved / 'README.md', resolved / 'readme.md']
                        resolved = next((p for p in candidates if p.is_file()), resolved)
                    if resolved.suffix.lower() == '.md' and resolved.is_file():
                        anchors = markdown_anchors(self.text(resolved))
                    elif resolved.suffix.lower() in {'.html', '.htm'}:
                        anchors = set(re.findall(r'\b(?:id|name)\s*=\s*["\']([^"\']+)["\']',
                                                 self.text(resolved)))
                    elif resolved.suffix.lower() == '.pdf' and re.fullmatch(r'page=[1-9][0-9]*', fragment):
                        stats['pdf_page_fragments_not_content_verified'] += 1
                        continue
                    else:
                        self.issue('markdown_links', 'Unsupported/unresolved fragment: ' + target,
                                   path, line)
                        continue
                    stats['heading_or_html_anchors_checked'] += 1
                    if fragment not in anchors:
                        self.issue('markdown_links', 'Missing anchor: ' + target, path, line)
        self.finish('markdown_links', **dict(stats))

    def latex(self):
        paths = [p for p in self.files if p.suffix == '.tex']
        texts = {p.resolve(): strip_tex(self.text(p)) for p in paths}
        roots = [p for p, text in texts.items() if re.search(r'\\documentclass\b', text)]
        roots = roots or list(texts)
        summaries = []
        for root in roots:
            reached, stack = set(), [root]
            while stack:
                path = stack.pop()
                if path in reached:
                    continue
                reached.add(path)
                if path not in texts:
                    texts[path] = strip_tex(self.text(path))
                for match in re.finditer(r'\\(?:input|include)\s*\{([^{}]+)\}', texts[path]):
                    target = path.parent / match[1]
                    if not target.suffix:
                        target = target.with_suffix('.tex')
                    target = target.resolve()
                    if not target.is_file() or not self.inside(target):
                        self.issue('latex_references', 'Missing/nonlocal input: ' + match[1],
                                   path, line_at(texts[path], match.start()))
                    else:
                        stack.append(target)
            labels, citations, references, bibs, bibkeys = {}, [], [], set(), {}
            for path in sorted(reached):
                text = texts[path]
                for match in re.finditer(r'\\label\s*\{([^{}]+)\}', text):
                    if match[1] in labels:
                        self.issue('latex_references', 'Duplicate label in ' + self.relative(root)
                                   + ': ' + match[1], path, line_at(text, match.start()))
                    labels[match[1]] = path
                pattern = r'\\(?:[A-Za-z]*cite[A-Za-z]*|nocite)\*?(?:\s*\[[^\]]*\]){0,2}\s*\{([^{}]+)\}'
                for match in re.finditer(pattern, text):
                    citations.extend((key.strip(), path, line_at(text, match.start()))
                                     for key in match[1].split(',') if key.strip() != '*')
                for match in re.finditer(r'\\(?:ref|eqref|pageref|autoref|nameref|cref|Cref|cpageref|Cpageref)'
                                         r'\*?\s*\{([^{}]+)\}', text):
                    references.extend((key.strip(), path, line_at(text, match.start()))
                                      for key in match[1].split(','))
                for match in re.finditer(r'\\hyperref\s*\[([^\]]+)\]', text):
                    references.append((match[1], path, line_at(text, match.start())))
                for match in re.finditer(r'\\(?:bibliography|addbibresource)(?:\s*\[[^\]]*\])?'
                                         r'\s*\{([^{}]+)\}', text):
                    for name in match[1].split(','):
                        target = path.parent / name.strip()
                        if not target.suffix:
                            target = target.with_suffix('.bib')
                        if not target.is_file() or not self.inside(target):
                            self.issue('latex_references', 'Missing/nonlocal bibliography: ' + name,
                                       path, line_at(text, match.start()))
                        else:
                            bibs.add(target.resolve())
                for match in re.finditer(r'\\bibitem(?:\s*\[[^\]]*\])?\s*\{([^{}]+)\}', text):
                    bibkeys[match[1]] = path
            for path in sorted(bibs):
                text = strip_tex(self.text(path))
                for match in re.finditer(r'^\s*@([A-Za-z]+)\s*[{(]\s*([^,\s]+)\s*,', text, re.MULTILINE):
                    if match[1].lower() in {'comment', 'string', 'preamble'}:
                        continue
                    if match[2] in bibkeys:
                        self.issue('latex_references', 'Duplicate bibliography key: ' + match[2],
                                   path, line_at(text, match.start()))
                    bibkeys[match[2]] = path
            for key, path, line in citations:
                if key not in bibkeys:
                    self.issue('latex_references', 'Unresolved citation: ' + key, path, line)
            for key, path, line in references:
                if key not in labels:
                    self.issue('latex_references', 'Unresolved LaTeX reference: ' + key, path, line)
            summaries.append({'document': self.relative(root), 'tex_files': len(reached),
                              'labels': len(labels), 'reference_uses': len(references),
                              'bibliography_keys': len(bibkeys), 'citation_uses': len(citations)})
        self.finish('latex_references', documents=summaries, tex_compilation_performed=False,
                    parser_scope='Literal commands after comment/verbatim removal; no TeX macro expansion')

    def archives(self):
        summaries = []
        for archive_name, record_name, pin, count, manifest_path in PINS:
            archive = self.root / 'artifacts' / archive_name
            record_path = self.root / 'artifacts' / record_name
            try:
                record = json.loads(self.text(record_path))
                expected = record['archive']
                require(record['status'] == 'PASS', 'Package record does not report PASS')
                require(Path(expected.get('path', expected.get('name', ''))).name == archive_name,
                        'Record names another archive')
                actual_hash = sha_file(archive)
                require(actual_hash == expected['sha256'] == pin, 'Archive SHA-256 mismatch')
                require(archive.stat().st_size == expected['bytes'], 'Archive size mismatch')
                require(expected['member_count'] == count, 'Recorded member count differs from pin')
                self.inputs[self.relative(archive)] = actual_hash
                with zipfile.ZipFile(archive) as z:
                    infos = z.infolist()
                    names = [entry.filename for entry in infos]
                    require(len(names) == count and len(set(names)) == count,
                            'ZIP member count mismatch or duplicate members')
                    for entry in infos:
                        parts = PurePosixPath(entry.filename)
                        require(not parts.is_absolute() and '..' not in parts.parts and
                                '\\' not in entry.filename and not entry.is_dir(),
                                'Unsafe/nonfile ZIP member: ' + entry.filename)
                    meta = record.get('embedded_manifest', record.get('generated_manifest'))
                    require(meta is not None, 'Missing manifest binding in record')
                    require(manifest_path.endswith(meta['path']), 'Unexpected manifest path')
                    manifest_bytes = z.read(manifest_path)
                    require(len(manifest_bytes) == meta['bytes'] and
                            sha_bytes(manifest_bytes) == meta['sha256'], 'Manifest hash/size mismatch')
                    manifest = json.loads(manifest_bytes)
                    if 'original_manifest' in record:
                        require(manifest == record['original_manifest'], 'External/embedded manifests differ')
                    if isinstance(manifest['files'], dict):
                        prefix = manifest_path.rsplit('/', 1)[0] + '/'
                        payload = {prefix + name: value for name, value in manifest['files'].items()}
                        require(manifest['member_count'] == count, 'Manifest count mismatch')
                        require(manifest['manifest_self_excluded'] is True, 'Manifest self-exclusion missing')
                        for name, receipt in record['base_member_readback'].items():
                            require(receipt['identical'] is True and receipt['base'] == receipt['readback']
                                    == manifest['files'][name], 'Historical member receipt mismatch: ' + name)
                        require(len(record['base_member_readback']) == record['preserved_base_members'],
                                'Historical receipt count mismatch')
                    else:
                        payload = {item['path']: item for item in manifest['files']}
                        require(len(payload) == len(manifest['files']) == manifest['source_file_count'],
                                'Original manifest file count mismatch')
                        require(manifest['manifest_not_self_listed'] is True and
                                manifest['archive_not_embedded'] is True, 'Self-exclusion declarations missing')
                    require(set(names) == set(payload) | {manifest_path}, 'Manifest does not cover exact member set')
                    require(manifest_path not in payload and not any(name.endswith(archive_name) for name in payload),
                            'Archive/manifest self-inclusion')
                    total_bytes = 0
                    for name, item in payload.items():
                        digest, size = hashlib.sha256(), 0
                        with z.open(name) as stream:
                            for block in iter(lambda: stream.read(1024 * 1024), b''):
                                digest.update(block)
                                size += len(block)
                        require(size == item['bytes'] and digest.hexdigest() == item['sha256'],
                                'Member hash/size mismatch: ' + name)
                        total_bytes += size
                if record.get('schema') == 'a11-extension6-package-record-v1':
                    copies = record['publication_files']
                    require(isinstance(copies, list) and bool(copies),
                            'Sixth-extension publication copy manifest is missing')
                    declared = set()
                    for item in copies:
                        copy_path = self.path(item['path'])
                        require(not Path(item['path']).is_absolute() and self.inside(copy_path),
                                'Publication copy path escapes repository')
                        require(item['path'] not in declared, 'Duplicate publication copy binding')
                        declared.add(item['path'])
                        require(copy_path.stat().st_size == item['bytes'] and
                                sha_file(copy_path) == item['sha256'],
                                'Publication copy changed: ' + item['path'])
                        self.inputs[self.relative(copy_path)] = item['sha256']
                    actual = {self.relative(p) for p in self.files
                              if self.relative(p).startswith('research/extension6/')}
                    require(declared == actual, 'Sixth-extension publication member set differs')
                summaries.append({'archive': self.relative(archive), 'status': 'PASS',
                                  'sha256': actual_hash, 'members': count,
                                  'payload_members_rehashed': len(payload),
                                  'payload_bytes_rehashed': total_bytes,
                                  'manifest_sha256': sha_bytes(manifest_bytes)})
            except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile, RuntimeError) as exc:
                self.issue('archive_integrity', str(exc), archive)
                summaries.append({'archive': self.relative(archive), 'status': 'FAIL'})
        self.finish('archive_integrity', archives=summaries, mathematical_validity_checked=False)

    def lean(self):
        paths = [p for p in self.files if p.suffix == '.lean']
        for path in paths:
            try:
                text = self.text(path)
                code = lean_code(text)
                for match in re.finditer(r'(?<![\w\'])\w+(?![\w\'])', code):
                    if match[0] in FORBIDDEN_LEAN:
                        self.issue('lean_placeholders', 'Forbidden Lean token: ' + match[0],
                                   path, line_at(code, match.start()))
            except (OSError, UnicodeError, ValueError) as exc:
                self.issue('lean_placeholders', str(exc), path)
        self.finish('lean_placeholders', files_checked=len(paths),
                    forbidden_tokens=sorted(FORBIDDEN_LEAN), nested_comments_and_strings_ignored=True,
                    compilation_performed=False)

    def final_artifacts(self):
        if not self.final:
            self.checks['final_artifacts'] = {'status': 'NOT_REQUESTED',
                'reason': 'PDF presence and actual Lean build-record checks require --final'}
            return
        pdf_records = []
        for name in self.pdfs:
            path = self.path(name)
            try:
                require(self.inside(path), 'PDF must be inside the publication repository')
                data = path.read_bytes()
                require(len(data) > 512 and b'%PDF-' in data[:1024] and b'%%EOF' in data[-2048:],
                        'Missing/truncated PDF header or EOF marker')
                digest = sha_bytes(data)
                self.inputs[self.relative(path)] = digest
                pdf_records.append({'path': self.relative(path), 'bytes': len(data), 'sha256': digest})
            except (OSError, ValueError) as exc:
                self.issue('final_artifacts', str(exc), path)
        path = self.path(self.lean_record)
        build = {}
        try:
            build = json.loads(self.text(path))
            require(build['status'] == 'PASS' and type(build['returncode']) is int and
                    build['returncode'] == 0, 'Lean record must report PASS and integer returncode 0')
            require(isinstance(build['compiler_version'], str) and build['compiler_version'].strip(),
                    'Lean record lacks compiler_version')
            command = build['command']
            require((isinstance(command, str) and bool(command.strip())) or
                    (isinstance(command, list) and bool(command) and
                     all(isinstance(part, str) and part for part in command)),
                    'Lean record lacks a concrete command')
            hashes = build['source_hashes']
            require(isinstance(hashes, dict) and hashes, 'Lean record lacks source_hashes mapping')
            bound = set()
            for name, expected_hash in hashes.items():
                require(not Path(name).is_absolute(), 'Lean source_hashes must use relative paths')
                source = (self.root / name).resolve()
                require(self.inside(source), 'Lean source hash path escapes repository')
                require(sha_file(source) == expected_hash, 'Lean source changed since recorded build: ' + name)
                self.inputs[self.relative(source)] = expected_hash
                bound.add(source)
            needed = {p.resolve() for p in self.files if p.suffix == '.lean' and p.name != 'lakefile.lean'}
            require(needed <= bound, 'Build record omits formalization sources: ' +
                    ', '.join(self.relative(p) for p in sorted(needed - bound)))
            # Optional artifact bindings may cover the .olean or actual compiler log.
            for name, expected_hash in build.get('output_hashes', {}).items():
                output = self.path(name)
                require(self.inside(output) and sha_file(output) == expected_hash,
                        'Lean output/log hash mismatch: ' + name)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            self.issue('final_artifacts', str(exc), path)
        pdf_build_path = self.root / 'verification' / 'pdf_build.json'
        pdf_build = {}
        try:
            pdf_build = json.loads(self.text(pdf_build_path))
            require(pdf_build['status'] == 'PASS', 'PDF build record must report PASS')
            actual_pdfs = {item['path']: item['sha256'] for item in pdf_records}
            recorded_pdfs = {}
            for item in pdf_build['builds']:
                require(type(item['returncode']) is int and item['returncode'] == 0,
                        'PDF build command did not succeed')
                require(type(item['pages']) is int and item['pages'] > 0,
                        'PDF page count is missing')
                require(item['source_hashes'], 'PDF build lacks source bindings')
                require(item['pdf'] not in recorded_pdfs, 'Duplicate PDF build record')
                recorded_pdfs[item['pdf']] = item['pdf_sha256']
                for name, expected_hash in dict(item['source_hashes'],
                                                **item['evidence_hashes']).items():
                    output = self.path(name)
                    require(not Path(name).is_absolute() and self.inside(output),
                            'PDF binding must be a repository-relative path')
                    require(sha_file(output) == expected_hash,
                            'PDF source/evidence changed since recorded build: ' + name)
                    self.inputs[self.relative(output)] = expected_hash
                source_name = 'paper/main_' + item['language'] + '.tex'
                require(source_name in item['source_hashes'] and
                        'paper/references.bib' in item['source_hashes'],
                        'PDF source or bibliography binding is missing')
            require(recorded_pdfs == actual_pdfs,
                    'PDF build record does not match the delivered PDFs')
        except (OSError, ValueError, KeyError, TypeError) as exc:
            self.issue('final_artifacts', str(exc), pdf_build_path)
        self.finish('final_artifacts', pdfs=pdf_records,
                    pdf_build_record=self.relative(pdf_build_path),
                    pdf_compiler_version=pdf_build.get('compiler_version'),
                    lean_record=self.relative(path), recorded_command=build.get('command'),
                    compiler_version=build.get('compiler_version'),
                    lean_compilation_executed_by_this_validator=False,
                    pdf_rendering_or_typesetting_verified=False)

    def run(self):
        for name, action in [('python_ast39', self.python), ('markdown_links', self.markdown),
                             ('latex_references', self.latex), ('lean_placeholders', self.lean),
                             ('archive_integrity', self.archives), ('final_artifacts', self.final_artifacts)]:
            try:
                action()
            except (OSError, ValueError, KeyError, TypeError) as exc:
                self.issue(name, 'Check could not finish: ' + str(exc))
                self.finish(name, incomplete=True)
        # Fail rather than mix source versions if another author saved during the scan.
        changed = []
        for name, digest in self.inputs.items():
            path = self.root / name
            if path.suffix == '.zip':
                continue  # Immutable ZIPs were pinned and fully streamed above.
            if not path.is_file() or sha_file(path) != digest:
                changed.append(name)
                self.issue('input_stability', 'Input changed during validation; rerun after saving', path)
        self.finish('input_stability', files_checked=len(self.inputs), changed=changed)
        errors = sum(i['severity'] == 'error' for i in self.issues)
        return {'schema': 'a11-publication-validation-v1', 'status': 'FAIL' if errors else 'PASS',
                'final_mode': self.final, 'publication_ready': self.final and errors == 0,
                'created_utc': datetime.now(timezone.utc).isoformat(), 'python': sys.version,
                'repository_root': str(self.root), 'excluded_directories': sorted(EXCLUDED),
                'checks': self.checks, 'issues': self.issues, 'error_count': errors,
                'input_sha256': dict(sorted(self.inputs.items())),
                'validator_sha256': sha_file(Path(__file__)),
                'limitations': ['AST parsing is not Python 3.9 execution or API compatibility.',
                    'Literal Markdown/TeX parsing does not implement every renderer or macro.',
                    'No network links fetched; archive hashing does not prove mathematics.',
                    'Lean lexical screening is not compilation; --final checks a supplied execution record.',
                    'PDF header/EOF presence checks do not certify rendering or manuscript correctness.']}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    parser.add_argument('--output', type=Path, help='New JSON report; existing outputs are refused')
    parser.add_argument('--final', action='store_true', help='Require PDFs and an actual source-bound Lean build record')
    parser.add_argument('--lean-record', type=Path, default=Path('verification/lean_build.json'))
    parser.add_argument('--pdf', type=Path, action='append', default=[], help='Repository-relative PDF; repeatable')
    args = parser.parse_args()
    require(args.root.is_dir(), 'Repository root does not exist')
    if args.output is not None:
        require(not args.output.exists(), 'Refusing to overwrite report: ' + str(args.output))
        require(args.output.parent.is_dir(), 'Report parent directory must already exist')
    result = Validator(args.root, args.final, args.pdf, args.lean_record).run()
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output is not None:
        with args.output.open('x', encoding='utf-8') as stream:
            stream.write(rendered)
        print(json.dumps({'status': result['status'], 'error_count': result['error_count'],
                          'final_mode': args.final, 'report': str(args.output),
                          'checks': {name: value['status'] for name, value in result['checks'].items()},
                          'issues': result['issues']}, ensure_ascii=False))
    else:
        print(rendered, end='')
    return 0 if result['status'] == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main())

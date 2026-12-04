"""validate_skill.py — check the master-architect skill package for errors and rebuild references/INDEX.md.

Usage:  python scripts/validate_skill.py [--write-index] [--run-tests] [--blender <path to blender.exe>]

Checks
  1. SKILL.md frontmatter: name == folder name, description present and <= 1024 chars.
  2. Every file path mentioned in SKILL.md / agents exists in the package.
  3. Skill modules: IDs (A###, B###, T###, X###) unique, contiguous, each with Use / Do / Check lines,
     A >= 100, B >= 100; every ID referenced anywhere resolves to a defined skill.
  4. Router table ID ranges in SKILL.md match the modules' real ranges.
  5. Agents: frontmatter has name + description; name == file name.
  6. All Python files compile; no tab/space mix; Python code blocks in markdown compile.
  7. Text files are UTF-8; no leftover placeholders (TODO, FIXME, XXX, lorem).
Exit code 0 = no errors (warnings allowed).
"""
import argparse
import glob
import os
import py_compile
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
ID_RE = re.compile(r'^### ([ABTX])(\d{3}) · (.+)$', re.M)
REF_RE = re.compile(r'(?<![A-Za-z0-9_])([ABTX])(\d{3})(?![0-9])')
RANGE_RE = re.compile(r'([ABTX])(\d{3})\s*[–-]\s*[ABTX]?(\d{3})')

errors, warnings = [], []


def err(m):
    errors.append(m)


def warn(m):
    warnings.append(m)


def read(p):
    with open(p, encoding='utf-8') as fh:
        return fh.read()


def frontmatter(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        if ':' in line:
            k, v = line.split(':', 1)
            v = v.strip()
            if v.startswith('"') and v.endswith('"'):
                v = v[1:-1].replace('\\"', '"')
            fm[k.strip()] = v
    return fm


def check_skill_md():
    p = os.path.join(ROOT, 'SKILL.md')
    t = read(p)
    fm = frontmatter(t)
    if not fm:
        err('SKILL.md: missing YAML frontmatter')
        return t
    if fm.get('name') != os.path.basename(ROOT):
        err(f"SKILL.md: name '{fm.get('name')}' != folder '{os.path.basename(ROOT)}'")
    d = fm.get('description', '')
    if not d:
        err('SKILL.md: empty description')
    elif len(d) > 1024:
        err(f'SKILL.md: description {len(d)} chars > 1024')
    n = len(t.splitlines())
    if n > 500:
        warn(f'SKILL.md is {n} lines (> 500): consider moving detail to references/')
    return t


def check_paths(text, src):
    for m in re.finditer(r'`((?:references|scripts|agents|assets|tests)/[^`\s]+?)`', text):
        rel = m.group(1).split('::')[0].rstrip('.,);')
        if any(ch in rel for ch in '*<>'):
            continue
        if not os.path.exists(os.path.join(ROOT, rel)):
            err(f'{src}: referenced path not found: {rel}')


def collect_skills():
    defs = {}
    files = sorted(glob.glob(os.path.join(ROOT, 'references', '**', '*.md'), recursive=True))
    for f in files:
        t = read(f)
        rel = os.path.relpath(f, ROOT).replace('\\', '/')
        heads = list(ID_RE.finditer(t))
        for i, m in enumerate(heads):
            sid = m.group(1) + m.group(2)
            if sid in defs:
                err(f'duplicate skill id {sid} in {rel} and {defs[sid]["file"]}')
            end = heads[i + 1].start() if i + 1 < len(heads) else len(t)
            body = t[m.end():end]
            for key in ('**Use:**', '**Do:**', '**Check:**'):
                if key not in body:
                    err(f'{sid} ({rel}): missing {key}')
            defs[sid] = {'file': rel, 'title': m.group(3).strip()}
    return defs


def check_ids(defs):
    for pre, minimum in (('A', 100), ('B', 100), ('T', 100), ('X', 1)):
        nums = sorted(int(k[1:]) for k in defs if k[0] == pre)
        if len(nums) < minimum:
            err(f'only {len(nums)} {pre}-skills (need >= {minimum})')
        if nums and nums != list(range(1, nums[-1] + 1)):
            missing = sorted(set(range(1, nums[-1] + 1)) - set(nums))
            err(f'{pre}-skill numbering has gaps: missing {missing[:10]}')
    md = glob.glob(os.path.join(ROOT, '**', '*.md'), recursive=True)
    for f in md:
        if os.path.basename(f) == 'INDEX.md':
            continue
        t = read(f)
        rel = os.path.relpath(f, ROOT).replace('\\', '/')
        for m in REF_RE.finditer(t):
            sid = m.group(1) + m.group(2)
            if sid not in defs:
                ctx = t[max(0, m.start() - 20):m.end() + 5].replace('\n', ' ')
                if re.search(r'[A-Z]\d{3}\s*kg|IS\s|SP\s|A\d{3}\s*x', ctx):
                    continue
                err(f'{rel}: reference {sid} has no definition  (…{ctx}…)')


def check_router(skill_text, defs):
    for line in skill_text.splitlines():
        if not line.startswith('|') or '`references/' not in line:
            continue
        files = re.findall(r'`(references/[^`]+\.md)`', line)
        rng = RANGE_RE.search(line.split('|')[-2] if line.count('|') >= 3 else line)
        if not files or not rng:
            continue
        pre, a, b = rng.group(1), int(rng.group(2)), int(rng.group(3))
        module = files[0]
        real = sorted(int(k[1:]) for k, v in defs.items() if v['file'] == module and k[0] == pre)
        if not real:
            err(f'router: {module} defines no {pre}-skills')
        elif (real[0], real[-1]) != (a, b):
            err(f'router: {module} says {pre}{a:03d}-{pre}{b:03d} but defines {pre}{real[0]:03d}-{pre}{real[-1]:03d}')


def check_agents():
    for f in sorted(glob.glob(os.path.join(ROOT, 'agents', '*.md'))):
        t = read(f)
        fm = frontmatter(t)
        name = os.path.splitext(os.path.basename(f))[0]
        if not fm:
            err(f'agent {name}: missing frontmatter')
            continue
        if fm.get('name') != name:
            err(f"agent {name}: frontmatter name '{fm.get('name')}' != file name")
        if not fm.get('description'):
            err(f'agent {name}: missing description')
        check_paths(t, f'agents/{name}.md')


def check_python():
    for f in glob.glob(os.path.join(ROOT, '**', '*.py'), recursive=True):
        rel = os.path.relpath(f, ROOT)
        try:
            py_compile.compile(f, doraise=True, cfile=os.devnull if os.name != 'nt' else None)
        except py_compile.PyCompileError as e:
            err(f'python syntax: {rel}: {e.msg.strip()[:200]}')
        src = read(f)
        if re.search(r'^\t+ ', src, re.M) or re.search(r'^ +\t', src, re.M):
            err(f'{rel}: mixed tabs/spaces')
    for f in glob.glob(os.path.join(ROOT, '**', '*.md'), recursive=True):
        t = read(f)
        for i, block in enumerate(re.findall(r'```python\n(.*?)```', t, re.S)):
            try:
                compile(block, f'{os.path.basename(f)}#block{i}', 'exec')
            except SyntaxError as e:
                err(f'{os.path.relpath(f, ROOT)}: python block {i} syntax error: {e}')


def check_text():
    for f in glob.glob(os.path.join(ROOT, '**', '*'), recursive=True):
        if os.path.isdir(f) or not f.endswith(('.md', '.py', '.json', '.ps1', '.sh', '.txt')):
            continue
        try:
            t = read(f)
        except UnicodeDecodeError:
            err(f'{os.path.relpath(f, ROOT)}: not UTF-8')
            continue
        if os.path.basename(f) == 'validate_skill.py':
            continue
        for bad in ('TODO', 'FIXME', 'lorem ipsum', 'XXX '):
            if bad in t:
                warn(f'{os.path.relpath(f, ROOT)}: contains "{bad}"')


def write_index(defs):
    lines = ['# master-architect skill index', '',
             f"{sum(1 for k in defs if k[0]=='A')} architecture skills (A), {sum(1 for k in defs if k[0]=='B')} Blender skills (B), "
             f"{sum(1 for k in defs if k[0]=='T')} theory/history/books skills (T), {sum(1 for k in defs if k[0]=='X')} 3D-tool skills (X). Generated by `scripts/validate_skill.py --write-index`.", '']
    cur = None
    for sid in sorted(defs, key=lambda k: ('ATBX'.index(k[0]), k)):
        d = defs[sid]
        if d['file'] != cur:
            cur = d['file']
            lines += ['', f'## `{cur}`', '']
        lines.append(f'- **{sid}** {d["title"]}')
    with open(os.path.join(ROOT, 'references', 'INDEX.md'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines) + '\n')


def run_tests(blender):
    tests = [[sys.executable, os.path.join(ROOT, 'tests', 'test_section_from_plan.py')],
             [sys.executable, os.path.join(ROOT, 'tests', 'test_sheet_builder.py')]]
    if blender:
        tests.append([blender, '-b', '--factory-startup', '--python', os.path.join(ROOT, 'tests', 'test_blender_helpers.py')])
    for cmd in tests:
        r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
        tail = [l for l in r.stdout.splitlines() if l.startswith(('RESULT', 'FAIL'))]
        name = os.path.basename(cmd[-1])
        if r.returncode != 0:
            err(f'test {name} failed: ' + '; '.join(tail[-5:]) + (r.stderr[-300:] if not tail else ''))
        else:
            print(f'  test {name}: ' + (tail[-1] if tail else 'ok'))


def main():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='replace')
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument('--write-index', action='store_true')
    ap.add_argument('--run-tests', action='store_true')
    ap.add_argument('--blender')
    a = ap.parse_args()
    skill_text = check_skill_md()
    check_paths(skill_text, 'SKILL.md')
    defs = collect_skills()
    check_ids(defs)
    check_router(skill_text, defs)
    check_agents()
    check_python()
    check_text()
    if a.write_index:
        write_index(defs)
    if a.run_tests:
        run_tests(a.blender)
    counts = {p: sum(1 for k in defs if k[0] == p) for p in 'ABTX'}
    print(f"skills: A={counts['A']} B={counts['B']} T={counts['T']} X={counts['X']} total={sum(counts.values())}; "
          f"agents={len(glob.glob(os.path.join(ROOT, 'agents', '*.md')))}")
    for w in warnings:
        print('WARN ', w)
    for e in errors:
        print('ERROR', e)
    print('VALIDATION', 'PASSED' if not errors else f'FAILED ({len(errors)} errors)')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()

"""Build the distributable master-architect package.
    python build_package.py [--blender <blender.exe>]
1. validates the skill (and runs the self-tests),
2. writes universal/master-architect_all_in_one.md (single knowledge file for chat AIs),
3. zips dist/master-architect-skill.zip (skill folder only, for Claude.ai upload) and
   dist/master-architect-package.zip (skill + installers + universal files)."""
import argparse
import glob
import os
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.join(ROOT, 'master-architect')
SKIP_DIRS = {'__pycache__', '_out', 'dist'}


def run_validator(blender):
    cmd = [sys.executable, os.path.join(SKILL, 'scripts', 'validate_skill.py'), '--write-index', '--run-tests']
    if blender:
        cmd += ['--blender', blender]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    print(r.stdout[-1500:])
    if r.returncode != 0:
        sys.exit('validation failed - package not built')


def all_in_one():
    order = ['SKILL.md', 'references/intake_and_research.md', 'references/sections_guide.md',
             'references/dimensions_standards.md']
    order += sorted(os.path.relpath(p, SKILL).replace('\\', '/') for p in glob.glob(os.path.join(SKILL, 'references', 'arch', '*.md')))
    order += sorted(os.path.relpath(p, SKILL).replace('\\', '/') for p in glob.glob(os.path.join(SKILL, 'references', 'theory', '*.md')))
    order += sorted(os.path.relpath(p, SKILL).replace('\\', '/') for p in glob.glob(os.path.join(SKILL, 'references', 'blender', '*.md')))
    order += sorted(os.path.relpath(p, SKILL).replace('\\', '/') for p in glob.glob(os.path.join(SKILL, 'references', 'tools', '*.md')))
    order += sorted(os.path.relpath(p, SKILL).replace('\\', '/') for p in glob.glob(os.path.join(SKILL, 'agents', '*.md')))
    order += ['references/INDEX.md']
    os.makedirs(os.path.join(ROOT, 'universal'), exist_ok=True)
    out = os.path.join(ROOT, 'universal', 'master-architect_all_in_one.md')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write('# master-architect — all-in-one knowledge file\n\nSingle-file edition for chat AIs. Paths like '
                 '`references/...` refer to sections below with the same name.\n\n')
        for rel in order:
            with open(os.path.join(SKILL, rel), encoding='utf-8') as src:
                fh.write(f'\n\n<!-- ===== FILE: {rel} ===== -->\n\n')
                fh.write(src.read())
    return out


def zip_dir(zf, folder, arc_root):
    for dirpath, dirnames, files in os.walk(folder):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in files:
            full = os.path.join(dirpath, f)
            zf.write(full, os.path.join(arc_root, os.path.relpath(full, folder)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--blender')
    a = ap.parse_args()
    run_validator(a.blender)
    aio = all_in_one()
    dist = os.path.join(ROOT, 'dist')
    os.makedirs(dist, exist_ok=True)
    skill_zip = os.path.join(dist, 'master-architect-skill.zip')
    with zipfile.ZipFile(skill_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
        zip_dir(zf, SKILL, 'master-architect')
    pkg_zip = os.path.join(dist, 'master-architect-package.zip')
    with zipfile.ZipFile(pkg_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
        zip_dir(zf, SKILL, 'master-architect-package/master-architect')
        for f in ('README.md', 'install.ps1', 'install.sh', 'build_package.py'):
            zf.write(os.path.join(ROOT, f), f'master-architect-package/{f}')
        zip_dir(zf, os.path.join(ROOT, 'universal'), 'master-architect-package/universal')
    for p in (aio, skill_zip, pkg_zip):
        print(f'{os.path.relpath(p, ROOT)}  {os.path.getsize(p) / 1024:.0f} KB')


if __name__ == '__main__':
    main()

"""Restore the already-versioned inputs, without downloads or modifying a game.

Usage: python prepare.py --repo /path/to/3D_Assets --out /new/empty-directory
Optional: --workshop includes individually archived component tests and inputs.
"""
import argparse, hashlib, json, shutil, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument('--repo', type=Path, required=True)
ap.add_argument('--out', type=Path, required=True)
ap.add_argument('--workshop', action='store_true')
args = ap.parse_args()
repo = args.repo.resolve()
out = args.out.resolve()
if out.exists() and (not out.is_dir() or any(out.iterdir())):
    raise SystemExit('Use a new empty output directory; nothing was overwritten.')
out.mkdir(parents=True, exist_ok=True)
names = ('aurora-bear', 'custard-courier')
pinned = json.loads((HERE/names[0]/'inputs.json').read_text())['revision']

def restore(path, dest, raw_sha=None, blob_sha=None):
    if dest.exists():
        raise RuntimeError(f'Unexpected duplicate output: {dest.name}')
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Read the pinned Git object rather than changes in the working tree.
    b = subprocess.check_output(['git','-C',str(repo),'show',pinned+':'+path])
    if raw_sha and hashlib.sha256(b).hexdigest()!=raw_sha:
        raise RuntimeError(f'SHA-256 mismatch: {path}')
    if blob_sha:
        tag=f'blob {len(b)}\0'.encode()+b
        digest=(hashlib.sha1 if len(blob_sha)==40 else hashlib.sha256)(tag).hexdigest()
        if digest!=blob_sha:
            raise RuntimeError(f'Git blob mismatch: {path}')
    dest.write_bytes(b)

for name in names:
    root=out/name
    for r in json.loads((HERE/name/'inputs.json').read_text())['inputs']:
        restore(r['path'],root/'inputs'/r['file'],r['sha256'],r['git_blob'])
    for p in (HERE/name).glob('*.py'):
        shutil.copy2(p,root/p.name)
if args.workshop:
    ws=out/'component-workshop'
    shutil.copytree(HERE/'component-workshop',ws)
    for job in json.loads((HERE/'component-workshop'/'existing-files.json').read_text()):
        for r in job['already_tracked']:
            dest=ws/job['workspace']/r['working_path']
            if dest.is_file():
                continue
            restore(r['repository_path'],dest,blob_sha=r['blob'])
    q=ws/'courier-assembly-qa'/'inputs'
    q.mkdir(parents=True,exist_ok=True)
    shutil.copy2(out/'custard-courier'/'inputs'/'issue-304.glb',q/'issue-304.glb')
    for issue in (324,327,329):
        src=out/'aurora-bear'/'inputs'/f'issue-{issue}.glb'
        shutil.copy2(src,ws/'polar-source'/src.name)
print('Restored 24 original bear + 24 original courier GLBs from the pinned repository objects.')

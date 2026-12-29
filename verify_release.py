#!/usr/bin/env python3
"""Check release inventory and run the curated evidence verifier."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
if sys.flags.optimize: raise SystemExit("Run without -O, so mathematical assertions execute")
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=root/'MANIFEST.sha256'
def paths():
    return {p.relative_to(root).as_posix() for p in root.rglob('*')
            if p.is_file() and p!=manifest and '.git' not in p.parts and '__pycache__' not in p.parts}
if '--refresh-manifest' in sys.argv:
    raw=''.join(f'{h(root/n)}  {n}\n' for n in sorted(paths()))
    manifest.write_text(raw)
    print('Manifest refreshed. Verify the approved content and rerun this tool without --refresh-manifest.')
    raise SystemExit(0)
items={}
for line in manifest.read_text().splitlines():
    digest,n=line.split('  ',1)
    assert n not in items and len(digest)==64 and '..' not in Path(n).parts and not Path(n).is_absolute()
    assert h(root/n)==digest, n
    items[n]=digest
assert set(items)==paths()
print('PASS outer release manifest',len(items),'files')
args=[sys.executable,'-B','check_evidence.py','--receipts']
if '--symbolic' in sys.argv: args.append('--symbolic')
subprocess.run(args,cwd=root/'evidence',check=True)
subprocess.run([sys.executable,'-B',str(root/'communication/figure_data.py')],cwd=root,check=True)
subprocess.run([sys.executable,'-B',str(root/'proof_checks/general_k_R1_check.py')],cwd=root,check=True)
subprocess.run([sys.executable,'-B',str(root/'structure_checks/run_checks.py')],cwd=root,check=True)
subprocess.run([sys.executable,'-B',str(root/'communication/network_data.py')],cwd=root,check=True)
print('PASS release source/data integrity and selected exact checks; not human peer review.')

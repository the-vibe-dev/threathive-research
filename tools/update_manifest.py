"""Record intended portfolio file bytes after review; run validate.py afterward."""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parents[1]
files={p.relative_to(root).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob('*')) if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts and p.name!='content-manifest.json'}
(root/'content-manifest.json').write_text(json.dumps({'schema':'threathive.portfolio-manifest.v1','files':files},indent=2)+'\n')
print(f'Recorded {len(files)} reviewed files')

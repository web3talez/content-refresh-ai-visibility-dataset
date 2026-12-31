"""Regenerate the public release manifest and checksums after an approved edit."""
import hashlib
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
exclude={'docs/file_inventory.json','SHA256SUMS'}
files=sorted(p for p in root.rglob('*')if p.is_file()and not set(p.relative_to(root).parts)&{'.git','__pycache__'})
records=[{'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}for p in files if p.relative_to(root).as_posix()not in exclude]
(root/'docs/file_inventory.json').write_text(json.dumps({'version':'1.0.0','coverage':'All release files except this inventory and SHA256SUMS. SHA256SUMS covers this inventory and every other non-self file. Git internals and interpreter caches are excluded.','files':records},indent=2)+'\n')
files=sorted(p for p in root.rglob('*')if p.is_file()and not set(p.relative_to(root).parts)&{'.git','__pycache__'}and p.name!='SHA256SUMS')
(root/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n'for p in files))
print('Release inventory and checksums updated.')

#!/usr/bin/env python3
"""Restore the original binary files from their numbered, byte-exact parts."""
import hashlib
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[1]

def restore():
    manifest = json.loads((ROOT / 'docs/archive_parts.json').read_text())
    for name, record in manifest.items():
        target = ROOT / name
        data = b''.join((ROOT / part).read_bytes() for part in record['parts'])
        if hashlib.sha256(data).hexdigest() != record['sha256']:
            raise ValueError(f'Archive parts fail SHA-256: {name}')
        if target.exists():
            if target.read_bytes() != data:
                raise ValueError(f'Existing archive differs: {name}')
        else:
            target.write_bytes(data)
        print(f'Original bytes verified: {name}')

if __name__ == '__main__':
    restore()

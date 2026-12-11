#!/usr/bin/env python3
"""Count the saved versions (incremental updates) in PDF files, and optionally write each one out.

Usage: python3 pdf_versions.py [--extract] file.pdf [more.pdf ...]
"""
import argparse, re
from pathlib import Path

ap = argparse.ArgumentParser(description='Count saved versions in PDFs; --extract writes each as name_versionN.pdf.')
ap.add_argument('--extract', action='store_true', help='write each saved version as its own PDF')
ap.add_argument('files', nargs='+', type=Path)
args = ap.parse_args()

for f in args.files:
    b = f.read_bytes()
    ends = [m.end() for m in re.finditer(rb'%%EOF[\r\n]*', b)]
    # A linearised ("fast web view") file has an extra %%EOF near the start that is not a version.
    if b'/Linearized' in b[:1024] and len(ends) > 1:
        ends = ends[1:]
    print(f'{f}: {len(ends)} saved version(s)')
    if args.extract and len(ends) > 1:
        for i, e in enumerate(ends, 1):
            out = f.with_name(f'{f.stem}_version{i}.pdf')
            out.write_bytes(b[:e])
            print(f'  wrote {out}')

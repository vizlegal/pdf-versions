#!/usr/bin/env python3
"""Build examples/sample.pdf: a one-page PDF saved three times (two incremental updates).

Usage: python3 examples/make_sample.py
"""
from pathlib import Path

def section(objs, base, prev=None):
    """One save: objects, xref table, trailer, %%EOF. base = byte offset where it starts."""
    out = bytearray(b'' if prev else b'%PDF-1.4\n')
    offs = {}
    for n, body in objs:
        offs[n] = base + len(out)
        out += b'%d 0 obj\n%s\nendobj\n' % (n, body)
    xref = base + len(out)
    out += b'xref\n'
    if prev is None:
        out += b'0 %d\n0000000000 65535 f \n' % (len(offs) + 1)
        out += b''.join(b'%010d 00000 n \n' % offs[n] for n in sorted(offs))
    else:
        out += b''.join(b'%d 1\n%010d 00000 n \n' % (n, offs[n]) for n in sorted(offs))
    out += b'trailer\n<< /Size 6 /Root 1 0 R%s >>\n' % (b' /Prev %d' % prev if prev else b'')
    out += b'startxref\n%d\n%%%%EOF\n' % xref
    return bytes(out), xref

def page_text(text):
    s = b'BT /F1 18 Tf 72 720 Td (%s) Tj ET' % text
    return b'<< /Length %d >>\nstream\n%s\nendstream' % (len(s), s)

v1, x1 = section([
    (1, b'<< /Type /Catalog /Pages 2 0 R >>'),
    (2, b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>'),
    (3, b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Contents 4 0 R '
        b'/Resources << /Font << /F1 5 0 R >> >> >>'),
    (4, page_text(b'Version 1: the original text, before redaction')),
    (5, b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>'),
], 0)
v2, x2 = section([(4, page_text(b'Version 2: [redacted]'))], len(v1), prev=x1)
v3, _ = section([(4, page_text(b'Version 3: the final text'))], len(v1) + len(v2), prev=x2)

out = Path(__file__).with_name('sample.pdf')
out.write_bytes(v1 + v2 + v3)
print(f'wrote {out}')

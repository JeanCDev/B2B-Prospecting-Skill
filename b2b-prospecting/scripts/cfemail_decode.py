#!/usr/bin/env python3
"""Decode Cloudflare 'data-cfemail' obfuscated emails in downloaded HTML files.

Use when a site's contact/privacy pages render emails as "[email protected]"
placeholders or hide them behind Cloudflare email protection. Cloudflare stores
each address as a hex string in a `data-cfemail="..."` attribute; the decode is
XOR of every byte with the first byte (the key).

Usage:
  python3 cfemail_decode.py /path/to/dir_or_file [--context 80]

Scans all .html files under the given path (or a single file), decodes every
data-cfemail found and prints the address with preceding context so you can
tell which inbox it belongs to (e.g. 'Encarregado da Proteção de Dados').

Real case (Exto 04/08): the LGPD/privacy footer's DPO email was only readable
via this decode -> canaldpo@exto.com.br and dpo@exto.com.br.
"""
import sys, re, glob, os

def decode(hexstr):
    if len(hexstr) % 2:
        return None
    try:
        key = int(hexstr[:2], 16)
        raw = bytes.fromhex(hexstr[2:])
        return ''.join(chr(b ^ key) for b in raw)
    except ValueError:
        return None

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    path = sys.argv[1]
    ctx = 80
    if '--context' in sys.argv:
        ctx = int(sys.argv[sys.argv.index('--context') + 1])
    files = [path] if os.path.isfile(path) else glob.glob(os.path.join(path, '*.html'))
    found = False
    for f in sorted(files):
        try:
            txt = open(f, encoding='utf-8', errors='ignore').read()
        except OSError:
            continue
        for m in re.finditer(r'data-cfemail="([0-9a-fA-F]+)"', txt):
            email = decode(m.group(1))
            if not email:
                continue
            found = True
            start = max(0, m.start() - ctx)
            snippet = re.sub(r'\s+', ' ', txt[start:m.start()]).strip()
            print(f"{os.path.basename(f)}: {email}  | contexto: ...{snippet[-60:]}...")
    if not found:
        print("Nenhum data-cfemail encontrado (e-mails não estão ofuscados por Cloudflare).")
        sys.exit(0)

if __name__ == '__main__':
    main()

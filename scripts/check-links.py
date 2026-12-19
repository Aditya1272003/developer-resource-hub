#!/usr/bin/env python3
"""Check internal Markdown links. With --external, also HEAD-check http(s) links."""
import pathlib, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r'\[[^\]]*\]\(([^)]+)\)')

def main():
    external = '--external' in sys.argv
    failures, checked, ext_checked, ext_failures = [], 0, 0, []
    for md in sorted(ROOT.rglob('*.md')):
        if '.git' in md.parts:
            continue
        for target in LINK.findall(md.read_text(errors='ignore')):
            target = target.strip().split('#')[0]
            if not target or target.startswith('mailto:'):
                continue
            if target.startswith(('http://', 'https://')):
                if external:
                    ext_checked += 1
                    try:
                        req = urllib.request.Request(target, method='HEAD', headers={'User-Agent': 'link-check'})
                        urllib.request.urlopen(req, timeout=10)
                    except Exception as e:
                        ext_failures.append(f'{md.relative_to(ROOT)} -> {target} ({e})')
                continue
            checked += 1
            if not (md.parent / target).resolve().exists():
                failures.append(f'{md.relative_to(ROOT)} -> {target}')
    print(f'Internal links checked: {checked}, failures: {len(failures)}')
    for f in failures:
        print('  BROKEN', f)
    if external:
        print(f'External links checked: {ext_checked}, failures: {len(ext_failures)}')
        for f in ext_failures:
            print('  EXT-FAIL', f)
    return 1 if failures else 0

if __name__ == '__main__':
    sys.exit(main())

"""承認ファイルの検査（コンビニ先生）。

social/threads-approved/*.json と social/pinterest-approved/*.json を読み、
本文SHA・画像SHA・alt（代替テキスト）・画像の枚数を確かめる。外部には何も送らない。
使い方：python3 tools/check_approval.py [ファイル ...]（省略時は全件）
"""
import glob
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIMITS = {'threads': 20, 'pinterest': 1}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(path):
    d = json.loads(Path(path).read_text())
    errors = []
    network = d.get('network')
    if network not in LIMITS:
        errors.append(f'network が threads / pinterest ではない: {network}')
    if sha(d.get('text', '').encode()) != d.get('textSha256'):
        errors.append('本文のSHAが一致しない')
    media = d.get('media') or []
    if not media:
        errors.append('画像がない')
    if network in LIMITS and len(media) > LIMITS[network]:
        errors.append(f'画像が多すぎる（{len(media)}枚）')
    for m in media:
        f = ROOT / m.get('file', '')
        if not f.is_file():
            errors.append(f'画像がない: {m.get("file")}')
            continue
        if sha(f.read_bytes()) != m.get('sha256'):
            errors.append(f'画像のSHAが一致しない: {m["file"]}')
        if not (m.get('alt') or '').strip():
            errors.append(f'alt がない: {m["file"]}')
    if d.get('costJPY', 0) != 0:
        errors.append('費用が0円ではない')
    if not d.get('publishAt'):
        errors.append('publishAt がない')
    return errors


def main(argv):
    files = argv or sorted(glob.glob(str(ROOT / 'social/*-approved/*.json')))
    failed = 0
    for f in files:
        errs = check(f)
        print(('NG ' if errs else 'OK ') + str(Path(f).relative_to(ROOT)))
        for e in errs:
            print('   - ' + e)
        failed += bool(errs)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

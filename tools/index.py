"""Build the portable catalogue. Python 3.8+, no third-party dependencies."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {'id', 'doi', 'citation', 'tags', 'use', 'zotero'}

def read(path):
    return path.read_text(encoding='utf-8-sig')

def build():
    rows, seen = [], set()
    for p in sorted((ROOT / 'papers').glob('*.md')):
        lines = read(p).splitlines()
        if not lines or lines[0] != '---' or '---' not in lines[1:]:
            raise ValueError(f'{p.name}: 缺元数据')
        meta = dict(s.split(': ', 1) for s in lines[1:lines.index('---', 1)])
        if FIELDS - meta.keys() or not all(meta[k].strip() for k in FIELDS) or meta['id'] != p.stem:
            raise ValueError(f'{p.name}: 元数据不完整或 ID 不匹配')
        doi = re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)', '', meta['doi'].strip().lower())
        if doi != '未提供':
            if doi in seen or not re.fullmatch(r'10\.\d{4,9}/\S+', doi):
                raise ValueError(f'{p.name}: 重复或无效 DOI {doi}')
            seen.add(doi)
        cells = [f"[{meta['citation']}](papers/{p.name})", meta['tags'], meta['use'], doi, meta['zotero']]
        rows.append('| ' + ' | '.join(c.replace('|', r'\|') for c in cells) + ' |')
    for p in [ROOT/'README.md', *(ROOT/'papers').glob('*.md'), *(ROOT/'topics').glob('*.md')]:
        for dest in re.findall(r'\[[^\]\n]*\]\(([^)\s]+)\)', read(p)):
            if re.match(r'^(?:https?://|#)', dest):
                continue
            target = (p.parent / dest.split('#')[0]).resolve()
            if ROOT not in target.parents or (target != ROOT/'INDEX.md' and not target.is_file()):
                raise ValueError(f'{p.name}: 链接无效 {dest}')
    topics = [f'- [{read(p).splitlines()[0].lstrip("# ")}](topics/{p.name})' for p in sorted((ROOT/'topics').glob('*.md'))]
    return '\n'.join(['# 文献索引', '', '自动生成，请编辑卡片而非本表。', '', '| 文献 | 主题标签 | 研究用途 | DOI | Zotero |','|---|---|---|---|---|',*rows,'','## 跨论文专题','',*topics,''])

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    text = build()
    path = ROOT / 'INDEX.md'
    if args.check:
        if not path.is_file() or read(path) != text:
            raise SystemExit('索引不是最新；请先重建。')
        print('OK')
    else:
        path.write_bytes(text.encode('utf-8'))

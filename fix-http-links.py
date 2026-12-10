#!/usr/bin/env python3
"""把 docs 內 http:// 外連改成 https://（僅限驗證過支援 https 的網域）。

規則：
- 跳過圍欄程式碼區塊（```）與行內程式碼（`...`），避免改到教學範例內的網址。
- 只換 /tmp/https_check.txt 中狀態碼不是 000 / 526 的網域（代表 TLS 可通）。
  000 = 連不上、526 = 憑證無效的網域維持 http://。
- 印出每個檔案的替換數與未處理的網域統計。
"""
import re
from pathlib import Path

check = {}
for line in Path('/tmp/https_check.txt').read_text().splitlines():
    parts = line.split(None, 1)
    if len(parts) == 2:
        check[parts[1].strip()] = parts[0].strip()

BAD = {'000', '526'}


def ok_domain(dom: str) -> bool:
    dom = dom.split(':')[0]
    code = check.get(dom)
    if code is None:
        return False
    return code not in BAD


URL_RE = re.compile(r'http://([A-Za-z0-9.\-]+(?::\d+)?)(?=[/?#\s"\'\)\]\}<>`]|$)')


def replace_line(line: str, counter: dict) -> str:
    # 跳過行內程式碼片段
    parts = re.split(r'(`[^`]*`)', line)
    out = []
    for part in parts:
        if part.startswith('`'):
            out.append(part)
            continue

        def sub(m):
            dom_full = m.group(1)
            dom = dom_full.split(':')[0]
            if ok_domain(dom_full):
                counter['replaced'] += 1
                return 'https://' + dom_full
            counter.setdefault('skipped_domains', {}).setdefault(dom, 0)
            counter['skipped_domains'][dom] += 1
            return m.group(0)

        out.append(URL_RE.sub(sub, part))
    return ''.join(out)


total = {'replaced': 0, 'skipped_domains': {}}
files_changed = 0
for path in sorted(Path('docs').rglob('*.md')):
    text = path.read_text(encoding='utf-8')
    lines = text.split('\n')
    before = total['replaced']
    in_fence = False
    new_lines = []
    for line in lines:
        if line.strip().startswith('```'):
            in_fence = not in_fence
            new_lines.append(line)
            continue
        if in_fence:
            new_lines.append(line)
            continue
        new_lines.append(replace_line(line, total))
    if total['replaced'] != before:
        path.write_text('\n'.join(new_lines), encoding='utf-8')
        files_changed += 1
        print(f'{total["replaced"] - before:3d}  {path}')

print(f'\n共替換 {total["replaced"]} 處，{files_changed} 個檔案')
print('未替換（網域 https 不通，維持 http）：')
for dom, n in sorted(total['skipped_domains'].items(), key=lambda x: -x[1]):
    print(f'  {n:3d}  {dom}  (https 狀態 {check.get(dom, "?")})')

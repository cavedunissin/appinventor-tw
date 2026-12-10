#!/usr/bin/env python3
"""檢查 VitePress 建置產出（dist）內的站內連結與圖片是否都存在。"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse

DIST = Path('docs/.vitepress/dist')
BASE = '/appinventor-tw/'

html_files = list(DIST.rglob('*.html'))
print(f'HTML 檔案：{len(html_files)}')

missing = []
checked_links = 0
checked_imgs = 0

HREF_RE = re.compile(r'''(?:href|src)="([^"]+)"''')


def resolve(url: str):
    """把站內連結換算成 dist 內的檔案路徑；回傳 None 表示非站內連結。"""
    u = urlparse(url)
    if u.scheme or u.netloc or not u.path:
        return None
    if not u.path.startswith(BASE):
        return None
    p = unquote(u.path[len(BASE):])
    return p


def exists(p: str):
    if p == '' or p.endswith('/'):
        return (DIST / p / 'index.html').exists() or (DIST / (p + '.html')).exists()
    if (DIST / p).is_file():
        return True
    if (DIST / (p + '.html')).is_file():
        return True
    if (DIST / p / 'index.html').is_file():
        return True
    return False


for f in html_files:
    text = f.read_text(encoding='utf-8', errors='ignore')
    for m in HREF_RE.finditer(text):
        url = m.group(1)
        if url.startswith('#') or url.startswith('data:'):
            continue
        p = resolve(url)
        if p is None:
            continue
        if url.startswith(BASE + 'assets/') or '/images/' in url or url.endswith(('.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.ico')):
            checked_imgs += 1
        else:
            checked_links += 1
        if not exists(p):
            missing.append((str(f.relative_to(DIST)), url))

print(f'站內連結：{checked_links}，圖片/資源：{checked_imgs}')
if missing:
    print(f'\n❌ 失效連結 {len(missing)} 條：')
    for src, url in missing[:40]:
        print(f'  {src}  ->  {url}')
    sys.exit(1)
print('\n✅ 全部站內連結與圖片皆有效')

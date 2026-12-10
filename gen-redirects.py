#!/usr/bin/env python3
"""為舊 slug「指令中文版」產生靜態轉址頁到「指令中文化」。

舊站（Google 協作平台遷移前）的元件頁網址使用「中文版」，新站改為「中文化」，
舊書籤與 Google 索引仍指向舊網址。本腳本為 components/ 下每一個含「中文化」的
檔案，在 docs/public/components/ 產生對應舊 slug 的轉址頁（目錄式與 .html 式兩種，
對應舊網址的兩種存取形式），以 meta refresh + JS + 純文字連結三重轉址。
注意：本站未啟用 cleanUrls，文章是扁平的 .html 檔，轉址目標必須是不帶尾端斜線的
乾淨網址（GitHub Pages 會由 .html 檔提供），帶尾端斜線會 404。
"""
from pathlib import Path
from urllib.parse import quote

SITE = 'https://cavedunissin.github.io/appinventor-tw'
SRC = Path('docs/components')
DST = Path('docs/public/components')
DST.mkdir(parents=True, exist_ok=True)

TEMPLATE = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="utf-8">
<title>頁面已移至新網址</title>
<link rel="canonical" href="{target}">
<meta http-equiv="refresh" content="0; url={target}">
<script>location.replace({target_js});</script>
<style>body{{font-family:system-ui,"Noto Sans TC","Microsoft JhengHei",sans-serif;color:#202124;margin:48px auto;max-width:640px;padding:0 24px;line-height:1.6}}a{{color:#000}}</style>
</head>
<body>
<p>本頁已移至新網址，正在前往新頁面……</p>
<p>若未自動跳轉，請點此連結：<a href="{target}">{target}</a></p>
</body>
</html>
"""

count = 0
for md in sorted(SRC.glob('*中文化*.md')):
    new_slug = md.name[:-3]  # 去掉 .md
    old_slug = new_slug.replace('中文化', '中文版')
    target = f'{SITE}/components/{quote(new_slug)}'
    target_js = "'" + target.replace("'", "\\'") + "'"
    html = TEMPLATE.format(target=target, target_js=target_js)
    (DST / old_slug).mkdir(parents=True, exist_ok=True)
    (DST / old_slug / 'index.html').write_text(html, encoding='utf-8')
    (DST / f'{old_slug}.html').write_text(html, encoding='utf-8')
    count += 1

print(f'產生 {count} 個舊 slug 轉址頁（目錄式 + .html 式，共 {count * 2} 個檔案）')

# -*- coding: utf-8 -*-
import sys
last=int(sys.argv[1])
rows=''.join('<div class="r"><b>Hari %d</b><a href="k%d.html">Kuis</a><a href="h%d.html">Hafalan</a></div>\n'%(d,d,d) for d in range(1,last+1))
H='''<!doctype html><html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Latihan JLPT N3 N2</title>
<style>:root{--bg:#f6f7fa;--fg:#1b1f2a;--a:#2c4f9e;--line:#d9dde6;--s:#fff}@media(prefers-color-scheme:dark){:root{--bg:#12151c;--fg:#e8ebf2;--a:#8fb0ff;--line:#333a48;--s:#1b2029}}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 system-ui,'Noto Sans JP',sans-serif;padding:24px 16px}main{max-width:560px;margin:0 auto}
h1{font-size:1.4rem}.r{display:flex;gap:10px;align-items:center;background:var(--s);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:8px 0}.r b{flex:1}
a{color:var(--a);font-weight:600;min-height:44px;display:inline-flex;align-items:center;padding:0 8px}</style></head><body><main><h1>Latihan JLPT N3 · N2</h1><p>Pilih hari, lalu kuis atau hafalan.</p>
%s</main></body></html>'''%rows
open('index.html','w',encoding='utf-8').write(H)

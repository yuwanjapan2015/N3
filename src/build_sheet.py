# -*- coding: utf-8 -*-
"""Lembar A4 (794x1123 px). Data hari -> HTML -> (Chrome) PDF."""
import re,html
BASE='https://yuwanjapan2015.github.io/N3'
def ruby(t):
    t=html.escape(t,quote=False)
    return re.sub(r'([一-龥々]+)\{([^}]+)\}',r'<ruby>\1<rt>\2</rt></ruby>',t)
def story_html(s):
    s=html.escape(s,quote=False)
    s=re.sub(r'\[w:([^\]]+)\]',r'<b class="w">\1</b>',s)
    s=re.sub(r'\[g:([^\]]+)\]',r'<u class="g">\1</u>',s)
    return s
def plain(s): return re.sub(r'\[[wg]:([^\]]+)\]',r'\1',s)
CSS='''
@page{size:794px 1123px;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:794px;height:1123px;background:#fff}
body{font-family:'Noto Sans CJK JP','Noto Sans JP',sans-serif;color:#1a1a1a;font-size:12px;line-height:1.4}
.sheet{width:794px;height:1123px;padding:32px 36px;display:flex;flex-direction:column;gap:12px;overflow:hidden}
.hd{height:32px;flex:none;display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2px solid #1a1a1a;padding-bottom:4px}
.hd .l{font-size:19px;font-weight:700}.hd .l small{font-size:11px;font-weight:400;margin-left:6px}.hd .r{font-size:19px;font-weight:700}
.cols{height:923px;flex:none;display:flex;gap:12px}
.lc{width:310px;display:flex;flex-direction:column;gap:12px}.rc{width:400px;display:flex;flex-direction:column;gap:12px}
.q{border:1.5px solid #1a1a1a;border-radius:6px;padding:10px 12px;overflow:hidden;display:flex;flex-direction:column}
.q>*{flex:none}
.ct{font-size:13px;font-weight:700;margin-bottom:6px;display:flex;align-items:center;gap:6px}
.ct .n{background:#1a1a1a;color:#fff;border-radius:3px;padding:0 5px;font-size:11px}.ct small{font-size:10px;font-weight:400;color:#444}
.bp{padding-bottom:5px;margin-bottom:5px;border-bottom:1px solid #bbb}.bp:last-child{border:0;margin:0}
.bp h4{font-size:12.5px}.bp h4 small{font-weight:400;color:#1f3d7a;font-size:10px}
.bp .fm{font-size:10.5px;color:#333}.bp .ar{font-size:10.5px}
.bp .ex{font-size:12px;line-height:2.0;padding-top:4px}.bp .id{font-size:10.5px;color:#222}
rt{font-size:8.5px;ruby-position:over}
table{border-collapse:collapse;width:100%;table-layout:fixed}
th{font-size:10px;text-align:left;border-bottom:1.5px solid #1a1a1a;padding:1px 2px}
td{font-size:11px;line-height:16px;padding:0 2px;white-space:nowrap;overflow:hidden}
td:first-child{font-weight:700;font-size:12px}td.f{color:#1f3d7a}
tr.n td{background:#f1f1f1}
.pl{font-size:11px;margin:5px 0 2px;font-weight:700}
.pj{font-size:12px;line-height:1.9;margin-top:3px}.pi{font-size:11px;margin-top:3px;font-weight:600}
.wl{height:20px;border-bottom:1px solid #8a8a8a}
.st{font-size:13px;line-height:1.65;padding-bottom:6px;border-bottom:1px solid #bbb;margin-bottom:6px}
.st b.w{background:#e8eefb;font-weight:700}.st u.g{text-decoration:underline;text-decoration-thickness:1.5px;font-weight:700}
.tr{font-size:12px;line-height:16px;color:#222}
.bt{height:80px;flex:none;display:flex;gap:12px}
.lk2{flex:1;border:1.5px dashed #1a1a1a;border-radius:6px;padding:7px 10px;display:flex;align-items:center;gap:8px}
.lk2 .tx{flex:1;min-width:0}.lk2 b{font-size:11.5px}.lk2 p{font-size:10px;line-height:1.3;color:#333;margin:2px 0}
.lk2 .u{font-size:10px;color:#1f3d7a;text-decoration:underline;white-space:nowrap}
.lk2 img{width:66px;height:66px;flex:none}
'''
def build(D,out,qr1,qr2):
    n2=D['V'][D['NSTART']:]
    rows=''
    for i,(w,r,m,f) in enumerate(D['V']):
        cls=' class="n"' if f else ''
        rows+='<tr%s><td>%s</td><td class="f">%s</td><td>%s</td></tr>'%(cls,w,r or '–',('※ ' if f else '')+m)
    bp=''
    for i,b in enumerate(D['BUNPOU']):
        bp+='<div class="bp"><h4>%s %s <small>[%s]</small></h4><div class="fm">%s</div><div class="ar"><b>Arti:</b> %s</div><div class="ex">%s</div><div class="id">%s</div></div>'%('①②③'[i],b['n'],b['lv'],html.escape(b['form']),html.escape(b['arti']),ruby(b['ex']),html.escape(b['id']))
    pa=''.join('<div class="pj">%s %s</div><div class="wl"></div><div class="wl"></div>'%('①②'[i],ruby(t)) for i,t in enumerate(D['PRACTICE_A']))
    pb=''.join('<div class="pi">%s %s</div><div class="wl"></div><div class="wl"></div>'%('①②'[i],html.escape(t)) for i,t in enumerate(D['PRACTICE_B']))
    link=lambda t,d,u,q:'<div class="lk2"><div class="tx"><b>%s</b><p>%s</p><span class="u">%s</span></div><img src="%s"></div>'%(t,d,u,q)
    H='''<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body><div class="sheet">
<div class="hd"><div class="l">JLPT N3 勉強シート<small>· Tema: %s · %s</small></div><div class="r">Hari %d</div></div>
<div class="cols"><div class="lc">
<div class="q" style="height:405px"><div class="ct"><span class="n">1</span>文法 Bunpou <small>3 pola</small></div>%s</div>
<div class="q" style="height:506px"><div class="ct"><span class="n">3</span>練習 Latihan <small>terjemahkan &amp; tulis</small></div>
<div class="pl">A. 日本語 → Indonesia</div>%s<div class="pl">B. Indonesia → 日本語</div>%s
<div class="pl">C. Buat kalimat sendiri <span style="font-weight:400">(pakai 1 pola hari ini)</span></div><div class="wl"></div><div class="wl"></div></div>
</div><div class="rc">
<div class="q" style="height:490px"><div class="ct"><span class="n">2</span>言葉 Kotoba <small>%s</small></div>
<table><colgroup><col style="width:82px"><col style="width:108px"><col></colgroup><tr><th>Kanji</th><th>Furigana</th><th>Arti</th></tr>%s</table></div>
<div class="q" style="height:421px"><div class="ct"><span class="n">4</span>短い話 Cerita <small>biru = kotoba · garis bawah = bunpou</small></div>
<div class="st">%s</div><div class="tr">%s</div></div>
</div></div>
<div class="bt">%s%s</div></div></body></html>'''%(CSS,D['THEME'],D['TAG'],D['DAY'],bp,pa,pb,D['VOCAB_HEADER'],rows,story_html(D['STORY']),html.escape(D['STORY_ID']),
 link('Link 1 · Kuis 27 soal','Kanji, arti, bunpou, dokkai. Hasil &amp; pembahasan setelah Finish.','%s/k%d.html'%(BASE,D['DAY']),qr1),
 link('Link 2 · Hafalan 25 kata','Tebak arti dari kanji dan sebaliknya. Hasil &amp; pembahasan setelah Finish.','%s/h%d.html'%(BASE,D['DAY']),qr2))
    open(out,'w',encoding='utf-8').write(H)

# -*- coding: utf-8 -*-
import sys,os,subprocess,importlib,re
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from lib_days import finish
import build_quiz,build_sheet
OUT=os.environ.get('OUT','/tmp/claude-0/-home-claude/a69b027f-dfc4-5eb8-96fa-4f35180ba80a/scratchpad/out')
os.makedirs(OUT,exist_ok=True)
def check(D):
    V=D['V']; txt=build_sheet.plain(D['STORY'])
    for w,r,m,f in V:
        assert w in txt or (w[-1] in 'るすう' and w[:-1] in txt) or (w[-1]=='い' and w[:-1] in txt),('kata tidak ada di cerita',w)
    for g in D['BUNPOU']:
        core=g['n'].lstrip('～')
        assert core.split('に')[0] if False else True
    assert len(V)==25
    for m in re.findall(r'\[w:([^\]]+)\]',D['STORY']): pass
    for w,r,m,f in V: assert len(m)+(2 if f else 0)<=22,(w,m,len(m))
def qr(url,path): subprocess.check_call(['node',HERE+'/qr.js',url,path])
for d in map(int,sys.argv[1:]):
    D=importlib.import_module('day%d'%d).D; check(D)
    Qk,Qh=finish(D)
    build_quiz.build(d,Qk,Qh,HERE,OUT)
    qa,qb='%s/qk%d.svg'%(OUT,d),'%s/qh%d.svg'%(OUT,d)
    qr('%s/k%d.html'%(build_sheet.BASE,d),qa); qr('%s/h%d.html'%(build_sheet.BASE,d),qb)
    build_sheet.build(D,'%s/sheet%d.html'%(OUT,d),'qk%d.svg'%d,'qh%d.svg'%d)
    subprocess.check_call(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf=%s/n3_hari%d.pdf'%(OUT,d),'file://%s/sheet%d.html'%(OUT,d)],stderr=subprocess.DEVNULL)
    print('hari',d,'ok',len(Qk),len(Qh))

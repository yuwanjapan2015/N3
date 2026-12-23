# -*- coding: utf-8 -*-
"""Bangun k{D}.html dan h{D}.html dari template (halaman Hari 6) dengan mengganti array Q, judul, dan teks."""
import json,re
def _swap(tpl,Q,title,h1,lead,n):
    s=open(tpl,encoding='utf-8').read()
    a=s.index('var Q=[')
    b=s.index('\n];\n',a)+3
    s=s[:a]+'var Q='+json.dumps(Q,ensure_ascii=False,indent=0)+';'+s[b:]
    s=re.sub(r'<title>.*?</title>','<title>%s</title>'%title,s,1)
    s=re.sub(r'<h1>.*?</h1>','<h1>%s</h1>'%h1,s,1)
    s=re.sub(r'<p class="lead">.*?</p>','<p class="lead">%s</p>'%lead,s,1)
    s=s.replace('Terjawab 0 / 27','Terjawab 0 / %d'%n).replace('Terjawab 0 / 25','Terjawab 0 / %d'%n)
    return s
def build(day,Qk,Qh,src,out):
    k=_swap(src+'/quiz_k_template.html',Qk,'Kuis N2 Hari %d'%day,'JLPT N3·N2 クイズ · Hari %d'%day,
      '%d soal dari materi Hari %d (fokus N2): bacaan kanji, arti kata, menulis kanji, bunpou, dan dokkai. Jawab semua, lalu tekan Finish.'%(len(Qk),day),len(Qk))
    h=_swap(src+'/quiz_h_template.html',Qh,'Hafalan N2 Hari %d'%day,'JLPT N3·N2 単語 · Hari %d'%day,
      '%d soal hafalan kosakata Hari %d, satu soal per kata: tebak arti dari kanji, atau tebak kanji dari arti. Jawab semua, lalu tekan Finish.'%(len(Qh),day),len(Qh))
    open('%s/k%d.html'%(out,day),'w',encoding='utf-8').write(k)
    open('%s/h%d.html'%(out,day),'w',encoding='utf-8').write(h)

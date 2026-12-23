# -*- coding: utf-8 -*-
"""Pembuat soal kuis otomatis (bacaan, arti, menulis kanji) dari daftar kata V."""
import random
VOICE={'か':'が','き':'ぎ','く':'ぐ','け':'げ','こ':'ご','さ':'ざ','し':'じ','す':'ず','せ':'ぜ','そ':'ぞ','た':'だ','ち':'ぢ','つ':'づ','て':'で','と':'ど','は':'ば','ひ':'び','ふ':'ぶ','へ':'べ','ほ':'ぼ'}
UNV={v:k for k,v in VOICE.items()}
SIM={'あ':'お','お':'あ','い':'え','え':'い','う':'お','ゆ':'よ','よ':'ゆ','や':'ゆ','わ':'は','り':'ろ','ろ':'り','み':'め','め':'み','し':'ち','ち':'し','つ':'す','す':'つ','ぬ':'め','ね':'れ','れ':'ね','る':'ろ','ふ':'ぶ','ほ':'ぼ','ぷ':'ぶ','ぶ':'ぷ','ぱ':'ば','ぽ':'ぼ','っ':'つ'}
def mutate(r):
    out=set()
    for i,c in enumerate(r):
        if c in VOICE: out.add(r[:i]+VOICE[c]+r[i+1:])
        if c in UNV: out.add(r[:i]+UNV[c]+r[i+1:])
        if c=='う': out.add(r[:i]+r[i+1:])
        if c in 'ょゅ' and (i+1>=len(r) or r[i+1]!='う'): out.add(r[:i+1]+'う'+r[i+1:])
        if c in 'んっ': out.add(r[:i]+r[i+1:])
        if c in SIM: out.add(r[:i]+SIM[c]+r[i+1:])
        if i+1<len(r) and r[i]!=r[i+1] and r[i+1] not in 'ゃゅょっ' and r[i] not in 'ゃゅょっ':
            out.add(r[:i]+r[i+1]+r[i]+r[i+2:])
    out.discard(r)
    return sorted(out)
def Qz(t,q,o,a,e,p=None):
    d={'t':t,'q':q,'o':o,'a':a,'e':e}
    if p: d['p']=p
    return d
def shuffle_with(correct,distract,rnd):
    o=[correct]+list(distract); rnd.shuffle(o); return o,o.index(correct)
def lv(V,i): return ' · N2' if V[i][3] else ''
def make_quiz1(V,read_idx,mean_idx,write_specs,bunpou,dokkai,seed):
    """V: (kata, furigana, arti, N2?). Hasil: 8 bacaan + 5 arti + 3 menulis + bunpou + dokkai."""
    rnd=random.Random(seed); Q=[]
    for i in read_idx:
        w,r,m,_=V[i]; cand=mutate(r); rnd.shuffle(cand); d=cand[:3]
        assert len(d)==3,(w,r)
        o,a=shuffle_with(r,d,rnd)
        Q.append(Qz('Bacaan kanji'+lv(V,i),w,o,a,f'{w} dibaca {r} ({m}).'))
    for i in mean_idx:
        w,r,m,_=V[i]
        others=[v[2] for j,v in enumerate(V) if j!=i and v[1]]
        o,a=shuffle_with(m,rnd.sample(others,3),rnd)
        Q.append(Qz('Arti kata'+lv(V,i),w,o,a,f'{w} ({r}) berarti {m}.'))
    for i,dist in write_specs:
        w,r,m,_=V[i]
        o,a=shuffle_with(w,dist,rnd)
        Q.append(Qz('Menulis kanji'+lv(V,i),f'「{r}」を漢字で書くと？',o,a,f'{r} = {w} ({m}).'))
    return Q+bunpou+dokkai
def make_hafalan(V,seed):
    """Satu soal per kata, bergantian kanji -> arti dan arti -> kanji."""
    rnd=random.Random(seed); Q=[]
    for i,(w,r,m,n2) in enumerate(V):
        others=[v for j,v in enumerate(V) if j!=i]
        d=rnd.sample(others,3)
        note=(w+'（'+r+'）' if r else w)+' = '+m+'.'
        if i%2==0:
            o,a=shuffle_with(m,[x[2] for x in d],rnd)
            Q.append(Qz('Kanji → arti'+(' · N2' if n2 else ''),w,o,a,note))
        else:
            o,a=shuffle_with(w,[x[0] for x in d],rnd)
            Q.append(Qz('Arti → kanji / kata'+(' · N2' if n2 else ''),'「'+m+'」',o,a,note))
    return Q

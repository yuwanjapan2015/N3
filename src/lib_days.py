# -*- coding: utf-8 -*-
import random
from gen import Qz,shuffle_with,make_quiz1,make_hafalan
def B(seed,t,q,right,wrong,e):
    o,a=shuffle_with(right,wrong,random.Random(seed)); return Qz(t,q,o,a,e)
def Dk(seed,t,p,q,right,wrong,e):
    o,a=shuffle_with(right,wrong,random.Random(seed)); return Qz(t,q,o,a,e,p)
def finish(D):
    V=D['V']
    Qk=make_quiz1(V,D['READ'],D['MEAN'],D['WRITE'],D['BQ'],D['DQ'],seed=D['DAY']*101)
    Qh=make_hafalan(V,seed=D['DAY']*7)
    return Qk,Qh

#!/usr/bin/env python3
"""Builds the card: src/card.js + src/locales/*.json (one file per language) -> roborock-buddy-card.js.
HACS installs that one file. Change the files in src/, then run: python3 build.py"""
import json,glob,os
h=os.path.dirname(os.path.abspath(__file__)); L={os.path.basename(f)[:-5]:json.load(open(f)) for f in sorted(glob.glob(h+'/src/locales/*.json'))}
keys=set().union(*(set(d['text']) for d in L.values())); pats=set().union(*(set(d['patterns']) for d in L.values())); errs=set().union(*(set(d['errors']) for d in L.values()))
for l,d in L.items():
    for n,a in (('text',keys),('patterns',pats),('errors',errs)):
        m=a-set(d[n]); 
        if m: print(f'{l}: {len(m)} missing in {n}:',sorted(m)[:6])
s=open(h+'/src/card.js').read(); m='{/*@LOCALES@*/}'; assert s.count(m)==1
open(h+'/roborock-buddy-card.js','w').write(s.replace(m,json.dumps(L,ensure_ascii=False,separators=(',',':'))))
print('built',os.path.getsize(h+'/roborock-buddy-card.js'),'bytes')

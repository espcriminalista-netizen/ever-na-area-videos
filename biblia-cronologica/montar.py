#!/usr/bin/env python3
"""Uso: montar.py PorBLivre.json PASTA_DEUTEROCANONICAL saida.html
Fontes: github.com/scrollmapper/bible_databases e .../bible_databases_deuterocanonical"""
import json,html,re,sys,os
P=os.path.dirname(os.path.abspath(__file__));js,A,out=sys.argv[1:4]
N="Gênesis,Êxodo,Levítico,Números,Deuteronômio,Josué,Juízes,Rute,1 Samuel,2 Samuel,1 Reis,2 Reis,1 Crônicas,2 Crônicas,Esdras,Neemias,Ester,Jó,Salmos,Provérbios,Eclesiastes,Cânticos,Isaías,Jeremias,Lamentações,Ezequiel,Daniel,Oseias,Joel,Amós,Obadias,Jonas,Miqueias,Naum,Habacuque,Sofonias,Ageu,Zacarias,Malaquias,Mateus,Marcos,Lucas,João,Atos,Romanos,1 Coríntios,2 Coríntios,Gálatas,Efésios,Filipenses,Colossenses,1 Tessalonicenses,2 Tessalonicenses,1 Timóteo,2 Timóteo,Tito,Filemom,Hebreus,Tiago,1 Pedro,2 Pedro,1 João,2 João,3 João,Judas,Apocalipse".split(',')
W=dict(zip(N,json.load(open(js))['books']));e=html.escape
def src(s):
    for f in (f'{A}/sources/en/{s}/{s}.md',f'{A}/etc/en/church_history/ante-nicene/{s}/{s}.md'):
        if os.path.exists(f): return f
    raise SystemExit('sem fonte: '+s)
def caps(n,cs):
    o=''
    for c,vs in cs:
        o+=f'<h2>{e(n)} {c}</h2><p>'
        for v,t in vs:
            if not t.strip(): continue
            o+=f'<i class=s>{e(t)}</i><br>' if v==0 else f'<sup>{v}</sup>{e(re.sub("<[^>]+>","",t))} '
        o+='</p>'
    return o
toc=body='';usados=set();feitos=falta=pf=pt=0
for i,l in enumerate(open(P+'/ordem.txt')):
    l=l.strip()
    if not l or l[0]=='#': continue
    k,*r=l.split('|')
    if k=='PARTE':
        toc+=f'<h3><a href="#n{i}">{e(r[0])}</a></h3>';body+=f'<h1 id=n{i} class=parte>{e(r[0])}</h1><p class=c>{e(r[1])}</p>'
    elif k=='B':
        b=W[r[0]];assert r[0] not in usados;usados.add(r[0])
        toc+=f'<div><a href="#n{i}">{e(r[0])}</a></div>'
        body+=f'<h1 id=n{i}>{e(r[0])}</h1>'+caps(r[0],[(c['chapter'],[(v['verse'],v['text']) for v in c['verses']]) for c in b['chapters']])
    else:
        s,n=r[:2];w=len(open(src(s)).read().split());pt+=w;f=f'{P}/traducoes/{s}.txt'
        if not os.path.exists(f):
            falta+=1;toc+=f'<div class=f>{e(n)} (a traduzir)</div>';continue
        feitos+=1;pf+=w;cs={}
        for x in open(f):
            m=re.match(r'(\d+):(\d+) (.+)',x)
            if x.strip(): cs.setdefault(int(m[1]),[]).append((int(m[2]),m[3]))
        toc+=f'<div><b><a href="#n{i}">{e(n)}</a></b></div>'
        body+=f'<h1 id=n{i}>{e(n)}</h1><p class=nota>{e(r[2]) if len(r)>2 else ""}</p>'+caps(n,cs.items())
assert usados==set(N),set(N)-usados
css='@page{size:A5;margin:14mm 12mm}body{font:10pt/1.35 "Liberation Serif",serif}h1{break-before:page;text-align:center;font-size:18pt}h1.parte{padding-top:55mm;font-size:22pt;color:#8a2b12}h1.t{break-before:auto;margin-top:40mm;font-size:24pt}h2{font-size:12pt;margin:10pt 0 3pt;break-after:avoid}h3{margin:9pt 0 2pt;font-size:11pt;break-after:avoid}sup{font-size:6.5pt;color:#8a2b12}p{margin:0 0 5pt;text-align:justify}.c{text-align:center}.nota{font-style:italic;color:#555}.f{color:#888}.toc{columns:2}a{color:inherit;text-decoration:none}'
open(out,'w').write(f'<!doctype html><html lang=pt-BR><meta charset=utf-8><title>Bíblia Cronológica com os Livros Excluídos</title><style>{css}</style><h1 class=t>Bíblia Cronológica<br>com os Livros Excluídos</h1><p class=c>Edição em andamento: {feitos} de {feitos+falta} livros excluídos traduzidos</p><h1>Sobre esta edição</h1><p>Os livros seguem a época da história que contam ou à qual são ligados, e não a data em que foram escritos. Muitas dessas datas são incertas ou discutidas, e a ordem escolhida é didática. A autoria de vários textos excluídos é apenas tradicional.</p><p>Os 66 livros tradicionais são da Bíblia Livre (licença Creative Commons Atribuição 3.0 Brasil). Os livros excluídos foram traduzidos por inteligência artificial a partir de versões em inglês, não das línguas originais, dando preferência ao sentido e ao contexto. Ainda não passaram por revisão humana.</p><p>No índice, os livros excluídos já traduzidos estão em negrito, e os que faltam, em cinza.</p><h1>Índice</h1><div class=toc>{toc}</div>{body}</html>')
print(f'{feitos} traduzidos, {falta} a traduzir; palavras {pf} de {pt}')

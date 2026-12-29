"""Gera as 5 opções de capa. Uso: python3 gerar.py"""
import math,random,pathlib,subprocess
D=pathlib.Path(__file__).resolve().parent
def tx(x,y,s,t,c,a='start',extra=''): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{a}" {extra}>{t}</text>'
S1,S2='Como desmascarar falsas memórias','com respeito à suposta vítima'
AU='Everton Douglas Silva Pereira'
def bloco(c,y=29,x=11,cs=None):
    cs=cs or c
    return tx(x,y,17,'O Limite',c)+tx(x,y+22,25.5,'da Palavra',c,extra='letter-spacing="-.5"')+tx(x+.6,y+34.5,6.2,S1,cs)+tx(x+.6,y+42,6.2,S2,cs)
op={}
# 1 A porta entreaberta
op[1]=('#14161c',f'''<defs><linearGradient id="l" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffd98a"/><stop offset=".62" stop-color="#ffd98a" stop-opacity="0"/></linearGradient></defs>
<rect y="158" width="141" height="54" fill="#0d0e12"/>
<path d="M78 158H104L138 212H22Z" fill="url(#l)"/>
<rect x="78" y="88" width="26" height="70" fill="#ffd98a"/>
<path d="M78 88 58 81V166L78 158Z" fill="#2b2f3a"/><circle cx="61.8" cy="125" r="1.1" fill="#ffd98a"/>
<path d="M76.8 158V86.8H105.2V158" fill="none" stroke="#3a3f4d" stroke-width="1.6"/>
<g fill="#14161c"><circle cx="93" cy="133.6" r="2.5"/><path d="M89.3 139.2q3.7-2.9 7.4 0l.5 10.3h-1.5l-.4 9.6h-1.8l-.5-8.6-.5 8.6h-1.8l-.4-9.6h-1.5z"/></g>
<path d="M90.6 159h4.8l5 24h-14.6z" fill="#14161c" opacity=".55"/>'''+bloco('#fbf1dc')+tx(11.6,201,6.4,AU,'#fbf1dc'))
# 2 As grades que viram pássaros
random.seed(4); g=''
for k in range(12):
    x=12+k*10.6; topo=88+ (k/11)**1.5*88
    g+=f'<rect x="{x:.1f}" y="{topo:.1f}" width="3.4" height="{214-topo:.1f}" fill="#1c3557"/>'
def ave(x,y,s,r,c): return f'<path transform="translate({x} {y}) rotate({r}) scale({s})" d="M-6 -2.6Q-2.6 -3.4 0 .2Q2.6 -3.4 6 -2.6Q2.8 -1.6 .5 2.6Q0 3.2 -.5 2.6Q-2.8 -1.6 -6 -2.6Z" fill="{c}"/>'
for (x,y,s,r) in [(50,93,.72,-8),(66,99,.85,6),(80,89,.9,-12),(92,111,.95,-4),(104,95,1.1,-14),(112,126,1.05,4),(125,107,1.3,-16),(122,84,1.35,-10)]:
    g+=ave(x,y,s,r,'#d9822b' if (x,y)==(122,84) else '#1c3557')
op[2]=('#f0e9da',g+bloco('#1c3557')+f'<rect y="190" width="141" height="24" fill="#1c3557"/>'+tx(11.6,202.5,6.4,AU,'#f0e9da'))
# 3 As aspas e o ponto de luz
op[3]=('#efe6d6',f'''<circle cx="104" cy="166" r="21" fill="#e9a227"/>'''+tx(4,232,190,'“','#a02c22')+bloco('#2a1512')+tx(11.6,201,6.4,AU,'#2a1512'))
# 4 O nó que se desfaz
random.seed(31); W=[]
for i in range(58):
    a=random.uniform(0,2*math.pi); q=random.uniform(.35,1)**.5
    W.append((45+31*q*math.cos(a),134+30*q*math.sin(a)))
W+=[(50,150),(62,163)]; pts=[]
for i in range(1,len(W)-2):                     # curva suave por pontos ao acaso
    p0,p1,p2,p3=W[i-1:i+3]
    for s in range(24):
        u=s/24
        pts.append(tuple(.5*(2*p1[k]+(p2[k]-p0[k])*u+(2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*u*u+(3*p1[k]-p0[k]-3*p2[k]+p3[k])*u**3) for k in (0,1)))
x0,y0=pts[-1]; xa,ya=pts[-2]; dx,dy=(x0-xa),(y0-ya); n=math.hypot(dx,dy); dx,dy=dx/n*16,dy/n*16
no='M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in pts)
fio=f'M{x0:.2f} {y0:.2f}C{x0+dx:.1f} {y0+dy:.1f} 74 176 98 176H143'
op[4]=('#0f2f36',f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{no}" stroke="#d8e6df" stroke-width=".75"/><path d="{fio}" stroke="#0f2f36" stroke-width="4"/><path d="{fio}" stroke="#ffb938" stroke-width="1.7"/></g>'+bloco('#f3efe0')+tx(11.6,201,6.4,AU,'#f3efe0'))
# 5 O texto riscado e a passagem
random.seed(17); b=''
for r in range(17):
    y=84+r*6.1; x=-4.
    meia=0 if r<6 else 11.5
    while x<142:
        w=random.uniform(9,30); e=x+w
        cx=96
        for a,z in ([(x,min(e,cx-meia)),(max(x,cx+meia),e)] if meia else [(x,e)]):
            if z-a>1.2: b+=f'<rect x="{a:.1f}" y="{y:.1f}" width="{z-a:.1f}" height="4.5" fill="#171310"/>'
        x=e+1.7
op[5]=('#d8452b',f'<defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe2a0"/><stop offset="1" stop-color="#ffc24d"/></linearGradient></defs><path d="M84.5 187.7V119H107.500V187.7Z" fill="url(#v)"/>'+b+'''<g fill="#171310" transform="translate(96 187.7) scale(1.25)"><circle cx="0" cy="-25.500" r="2.5"/><path d="M-3.7-19.900q3.700-2.900 7.400 0l.5 10.300h-1.500l-.4 9.600h-1.800l-.5-8.600-.5 8.600h-1.800l-.4-9.600h-1.500z"/></g>'''+bloco('#fff4e0')+tx(11.6,201,6.4,AU,'#fff4e0'))
for k,(fundo,corpo) in op.items():
    (D/f'capa-{k}.html').write_text(f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>
@font-face{{font-family:G;src:url(../fontes/eb-garamond-latin-500-normal.woff2);font-weight:500}}
@page{{size:140mm 210mm;margin:0}}*{{margin:0}}html{{background:{fundo}}}body{{width:141mm;height:210mm;overflow:hidden;background:{fundo};-webkit-print-color-adjust:exact}}
svg{{display:block;width:140mm;height:210mm;overflow:visible}}text{{font-family:G;font-weight:500}}</style>
<svg viewBox="0 0 140 210" xmlns="http://www.w3.org/2000/svg"><rect x="-1" y="-1" width="145" height="215" fill="{fundo}"/>{corpo}</svg></html>''',encoding='utf8')
JS="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:529,height:794},deviceScaleFactor:2.4});for(let k=1;k<6;k++){await p.goto('file://%s/capa-'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/capa-'+k+'.png'})}await b.close()})()"%(D,D)
subprocess.run(['node','-e',JS],check=True)
from PIL import Image,ImageDraw,ImageFont
f=[Image.open(D/f'capa-{k}.png').convert('RGB').resize((640,960)) for k in range(1,6)]
m=Image.new('RGB',(5*640+6*50,960+190),'#dcdcdc'); d=ImageDraw.Draw(m); ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',70) if pathlib.Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf').exists() else ImageFont.load_default(70)
for i,x in enumerate(f):
    X=50+i*690; m.paste(x,(X,50)); d.text((X+320,1080),str(i+1),fill='#222',font=ft,anchor='mm')
m.save(D/'comparacao.png')

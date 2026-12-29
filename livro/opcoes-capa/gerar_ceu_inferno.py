"""Capas A, B e C: céu e inferno. Uso: python3 gerar_ceu_inferno.py"""
import math,random,pathlib,subprocess
from PIL import Image,ImageDraw,ImageFont
D=pathlib.Path(__file__).resolve().parent
def tx(x,y,s,t,c,a='start',e=''): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{a}" {e}>{t}</text>'
S1,S2,AU='Como desmascarar falsas memórias','com respeito à suposta vítima','Everton Douglas Silva Pereira'
def bloco(c,x=11,a='start',y=29):
    d=.6 if a=='start' else 0
    return tx(x,y,17,'O Limite',c,a)+tx(x,y+22,25.5,'da Palavra',c,a,'letter-spacing="-.5"')+tx(x+d,y+34.5,6.2,S1,c,a)+tx(x+d,y+42,6.2,S2,c,a)
# homem em pé: pés em (0,0), 48 de altura
MEIO='M0 -40.2H1.5V-38.6Q1.7 -37.7 3.4 -37.2L5.6 -36.4Q7.2 -35.7 7.5 -33.6L8.9 -22.6Q9 -20.4 8.2 -19.4Q7.2 -19 7 -20.4L5.2 -31.2L4.9 -22L4.3 -1.6L6 -.5V0H1.6L.9 -19.6H0Z'
def homem(c,lado=0):
    cab='<ellipse cy="-43.7" rx="3.1" ry="4"/>'
    d=f'<path d="{MEIO}"/>'; e=f'<g transform="scale(-1 1)">{d}</g>'
    return f'<g fill="{c}">{cab}{d}{e}</g>'
def bez(p,t):
    a,b,c,d=p; u=1-t
    return tuple(u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t**3*d[k] for k in (0,1))
def pena(x,y,ang,L,w):
    return f'<path transform="translate({x:.2f} {y:.2f}) rotate({ang:.1f})" d="M0 {-w*.3:.2f}C{L*.3:.2f} {-w*.62:.2f} {L*.8:.2f} {-w*.62:.2f} {L:.2f} 0C{L*.85:.2f} {w*.55:.2f} {L*.35:.2f} {w*.6:.2f} 0 {w*.3:.2f}Z"/>'
def asa_anjo(c,sep):
    P=[(3,-35),(11,-50),(24,-58),(38,-54)]; s=''
    for n,L0,L1,w,a0,a1 in ((15,17,31,4.6,82,4),(13,10,17,4,78,-2),(11,5,8.5,3.4,70,-10)):
        for i in range(n):
            t=i/(n-1); x,y=bez(P,t); s+=pena(x,y,a0+(a1-a0)*t**1.25,L0+(L1-L0)*t,w)
    x=[bez(P,i/20) for i in range(21)]
    osso='M'+'L'.join(f'{a:.2f} {b:.2f}' for a,b in x)
    return f'<g fill="{c}" stroke="{sep}" stroke-width=".32" stroke-linejoin="round">{s}</g><path d="{osso}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
def asa_demo(c,sep):
    W=(19,-56); T=[(58,-47),(52,-25),(36,-14),(19,-13)]; fim=(3,-24)
    p=f'M3 -36Q9 -50 {W[0]} {W[1]}Q42 -63 {T[0][0]} {T[0][1]}'; ant=T[0]
    for q in T[1:]+[fim]:
        m=((ant[0]+q[0])/2,(ant[1]+q[1])/2); f=.42
        p+=f'Q{m[0]+(W[0]-m[0])*f:.1f} {m[1]+(W[1]-m[1])*f:.1f} {q[0]} {q[1]}'; ant=q
    dedos=''.join(f'<path d="M{W[0]} {W[1]}Q{(W[0]+x)/2+3:.1f} {(W[1]+y)/2-3:.1f} {x} {y}"/>' for x,y in T[1:])
    return f'<path d="{p}Z" fill="{c}"/><path d="M17.500 -55L19.500 -62.500L21.500 -56Z" fill="{c}"/><g fill="none" stroke="{sep}" stroke-width=".5">{dedos}</g>'
CHIFRE='M1.1 -46.700Q4.200 -47.600 4.300 -52.600Q6.900 -47.200 2.900 -44.200Z'
esp=lambda s:f'<g transform="scale(-1 1)">{s}</g>'
def chamas(y,h,n,c,seed,x0=0,x1=141):
    r=random.Random(seed); p=f'M{x0-2} 214V{y}'; x=x0-2; w=(x1-x0+4)/n
    for i in range(n):
        k=r.uniform(.45,1)*h; m=x+w*r.uniform(.35,.65)
        p+=f'C{x+w*.05:.1f} {y-k*.35:.1f} {m+w*.28:.1f} {y-k*.55:.1f} {m:.1f} {y-k:.1f}C{m+w*.62:.1f} {y-k*.6:.1f} {x+w*.8:.1f} {y-k*.2:.1f} {x+w:.1f} {y}'; x+=w
    return f'<path d="{p}V214Z" fill="{c}"/>'
op={}
# A: o reflexo
H=141
raios=''.join(f'<path d="M70 104L{70+260*math.cos(a):.1f} {104+260*math.sin(a):.1f}L{70+260*math.cos(a+.075):.1f} {104+260*math.sin(a+.075):.1f}Z"/>' for a in [math.pi+i*math.pi/21 for i in range(-1,23)])
op['A']=('#f6ead0',f'''<defs><radialGradient id="c" gradientUnits="userSpaceOnUse" cx="70" cy="106" r="125"><stop stop-color="#fffdf4"/><stop offset=".5" stop-color="#f9ecca"/><stop offset="1" stop-color="#eccf8e"/></radialGradient>
<linearGradient id="i" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#7d1210"/><stop offset=".72" stop-color="#6b100f"/><stop offset="1" stop-color="#2a0708"/></linearGradient><clipPath id="k"><rect x="-1" y="-1" width="145" height="{H+1}"/></clipPath></defs>
<rect x="-1" y="-1" width="145" height="{H+1}" fill="url(#c)"/><g clip-path="url(#k)" fill="#fff" opacity=".38">{raios}</g>
<rect x="-1" y="{H}" width="145" height="75" fill="url(#i)"/>
<g transform="translate(70 {H}) scale(.93)"><g>{asa_anjo('#ffffff','#d2a955')}{esp(asa_anjo('#ffffff','#d2a955'))}</g>{homem('#2a1a14')}<ellipse cy="-52.500" rx="5.600" ry="1.500" fill="none" stroke="#c98a12" stroke-width=".9"/></g>
<g transform="translate(70 {H}) scale(.93 -.85)">{asa_demo('#e5361f','#7d1210')}{esp(asa_demo('#e5361f','#7d1210'))}{homem('#0c0203')}<g fill="#0c0203"><path d="{CHIFRE}"/>{esp(f'<path d="{CHIFRE}"/>')}</g></g>'''
+bloco('#2a1a14',70,'middle',26)+tx(70,205,6.4,AU,'#ffe9c4','middle'))
# B: um homem, duas asas
def lados(f): return f'<g clip-path="url(#e)">{f("#1d2b45")}</g><g clip-path="url(#d)">{f("#ffe9cf")}</g>'
op['B']=('#f4ecdb',f'''<defs><clipPath id="e"><rect x="-1" y="-1" width="71" height="215"/></clipPath><clipPath id="d"><rect x="70" y="-1" width="75" height="215"/></clipPath>
<linearGradient id="ce" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#bfdcea"/><stop offset="1" stop-color="#fbf4e2"/></linearGradient><linearGradient id="in" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#170607"/><stop offset="1" stop-color="#6d0f0d"/></linearGradient></defs>
<rect x="-1" y="-1" width="71" height="215" fill="url(#ce)"/><rect x="70" y="-1" width="75" height="215" fill="url(#in)"/>
<g clip-path="url(#d)">{chamas(190,24,7,'#a81c12',5,66,146)}{chamas(191,15,8,'#e0451a',8,66,146)}{chamas(195,9,9,'#2a0708',6,66,146)}</g>
<g transform="translate(70 187) scale(1.12 1.42)"></g>
<g transform="translate(70 186) scale(1.3)"><g clip-path="none" transform="translate(0 0)">{esp(f'<g transform="translate(0 -4) scale(.9)">'+asa_anjo('#ffffff','#7fa6bd')+'</g>')}<g transform="translate(0 -4) scale(.86 .9)">{asa_demo('#c8261a','#3a0a0a')}</g></g></g>
<g clip-path="url(#e)"><g transform="translate(70 186) scale(1.3)">{homem('#1d2b45')}<path d="M0 -51H-1A5 1.500 0 0 0 -1 -54H0" fill="none"/></g></g>
<g clip-path="url(#d)"><g transform="translate(70 186) scale(1.3)">{homem('#ff6a3a')}<path d="{CHIFRE}" fill="#ff6a3a"/></g></g>
<g clip-path="url(#e)"><ellipse cx="70" cy="117.500" rx="8" ry="2.300" fill="none" stroke="#e0a11c" stroke-width="1.3"/></g>'''
+lados(lambda c:bloco(c,70,'middle',26))+lados(lambda c:tx(70,204,6.4,AU,c,'middle')))
# C: a pena que cai
r=random.Random(12); barb=''
for lado in (-1,1):
    for i in range(74):
        t=i/73; y=-44+82*t; w=(13.5 if lado<0 else 10)*math.sin(math.pi*min(1,.06+t*.93))**.55*(1-.25*t)
        if r.random()<.05: w*=.7
        barb+=f'<path d="M{1.6*math.sin(t*3):.2f} {y+3:.2f}Q{lado*w*.6:.2f} {y+.5:.2f} {lado*w:.2f} {y-5.5+r.uniform(-.4,.4):.2f}"/>'
bras=''.join(f'<circle cx="{r.uniform(8,134):.1f}" cy="{r.uniform(118,184):.1f}" r="{r.uniform(.25,.85):.2f}" opacity="{r.uniform(.4,1):.2f}"/>' for _ in range(60))
op['C']=('#cfe3ea',f'''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#a9cddd"/><stop offset=".36" stop-color="#f7e8c6"/><stop offset=".52" stop-color="#d9743c"/><stop offset=".7" stop-color="#6a1212"/><stop offset="1" stop-color="#140405"/></linearGradient>
<linearGradient id="p" gradientUnits="userSpaceOnUse" x1="0" y1="-46" x2="0" y2="44"><stop stop-color="#fff"/><stop offset=".55" stop-color="#fff6e6"/><stop offset=".78" stop-color="#ff9a3c"/><stop offset=".93" stop-color="#3a0b08"/></linearGradient></defs>
<rect x="-1" y="-1" width="145" height="215" fill="url(#g)"/>{chamas(186,30,7,'#8e1711',3)}<g fill="#ffb347">{bras}</g>
<g transform="translate(74 128) rotate(24)" fill="none" stroke="url(#p)" stroke-linecap="round"><g stroke-width="1.25">{barb}</g><path d="M0 -46Q3 0 .4 52" stroke-width="1.3"/></g>
{chamas(190,20,8,'#cf3a17',9)}{chamas(195,12,9,'#17050a',4)}'''+bloco('#1c2433')+tx(11.6,204.5,6.4,AU,'#ffe9c4'))
for k,(f,c) in op.items():
    (D/f'capa-{k}.html').write_text(f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>
@font-face{{font-family:G;src:url(../fontes/eb-garamond-latin-500-normal.woff2);font-weight:500}}
@page{{size:140mm 210mm;margin:0}}*{{margin:0}}html{{background:{f}}}body{{width:141mm;height:210mm;overflow:hidden;-webkit-print-color-adjust:exact}}
svg{{display:block;width:140mm;height:210mm;overflow:visible}}text{{font-family:G;font-weight:500}}</style><svg viewBox="0 0 140 210" xmlns="http://www.w3.org/2000/svg">{c}</svg></html>''',encoding='utf8')
JS="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:529,height:794},deviceScaleFactor:2.4});for(const k of 'ABC'){await p.goto('file://%s/capa-'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/capa-'+k+'.png'})}await b.close()})()"%(D,D)
subprocess.run(['node','-e',JS],check=True)
m=Image.new('RGB',(3*800+4*50,1200+190),'#dcdcdc'); d=ImageDraw.Draw(m); ft=ImageFont.load_default(80)
for i,k in enumerate('ABC'):
    X=50+i*850; m.paste(Image.open(D/f'capa-{k}.png').convert('RGB').resize((800,1200)),(X,50)); d.text((X+400,1320),k,fill='#222',font=ft,anchor='mm')
m.save(D/'comparacao-ceu-inferno.png')

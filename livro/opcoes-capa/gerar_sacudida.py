"""Capa F (aprovada): a mão sacode a menina, as maria-chiquinhas sobem e a sombra ganha chifres.
Uso: python3 gerar_sacudida.py && python3 ../montar.py"""
import pathlib,subprocess,re
D=pathlib.Path(__file__).resolve().parent
src=(D/'gerar_dedo.py').read_text(encoding='utf8')
exec(src[:src.index('def capa(')].replace('__file__','str(D/"x")'))
def r(a,b,n=1):
    global M
    assert M.count(a)==n,(a,M.count(a)); M=M.replace(a,b)
SOBE='M4.300 -41.500C7.400 -42.300 9.700 -46 8.800 -55.500C11.200 -53.500 12 -52 12.500 -50.300C13.800 -44.500 11.800 -38.300 6.300 -36.600Z'
r(CHIQ,SOBE,2)
# rosto de susto: olhos arregalados, sobrancelhas aflitas, boca aberta
r('<path d="M-3.300 -35.600q.9 .8 1.800 0M1.500 -35.600q.9 .8 1.800 0M-1 -32.800h2" fill="none" stroke="#3b2117" stroke-width=".45"/>',
 '<g fill="#fff8ec"><ellipse cx="-2.500" cy="-36" rx="1.250" ry="1.450"/><ellipse cx="2.500" cy="-36" rx="1.250" ry="1.450"/></g><g fill="#3a1f14"><circle cx="-2.500" cy="-36.100" r=".95"/><circle cx="2.500" cy="-36.100" r=".95"/></g><g fill="#ffffff"><circle cx="-2.150" cy="-36.500" r=".3"/><circle cx="2.850" cy="-36.500" r=".3"/></g><path d="M-3.900 -36.200Q-2.500 -38.500 -1.200 -36.400M3.900 -36.200Q2.500 -38.500 1.200 -36.400" fill="none" stroke="#3b2117" stroke-width=".42"/>'
 '<path d="M-4.300 -38Q-3 -38.900 -1.500 -39.300M4.300 -38Q3 -38.900 1.500 -39.300" fill="none" stroke="#3b2117" stroke-width=".6"/>'
 '<path d="M-1.450 -31.900C-1.300 -33.700 1.300 -33.700 1.450 -31.900C.9 -32.200 -.9 -32.200 -1.450 -31.900Z" fill="#6b1a18" stroke="#5a2018" stroke-width=".3"/>')
for s in (-1,1):
    r(f'<ellipse cx="{6*s}" cy=".3" rx="3.600" ry="2.300" fill="#7a2a22"/>',f'<path d="M{5.5*s} -1L{6.3*s} 4" stroke="#fff6e0" stroke-width="2.600"/><ellipse cx="{7*s}" cy="6" rx="3.300" ry="1.900" fill="#7a2a22" transform="rotate({14*s} {7*s} 6)"/>')
r('translate(20 -5.200)','translate(24 -2.600) rotate(-12 -4 -5)')
GY,INC=174,-5                                         # menina no ar, inclinada pelo puxão
import math
def gg(x,y):
    X,Y=-x*1.1,y*1.1; a=math.radians(INC); return MX+X*math.cos(a)-Y*math.sin(a),GY+X*math.sin(a)+Y*math.cos(a)
C='#2b0910'
# mãos com dedos
LIN='#8a4a30'
def aponta(p):
    k=f'fill="{p}" stroke="{LIN}" stroke-width=".28" stroke-linejoin="round"'
    return (f'<path d="M-1.200 -1.350C.4 -1.700 1.800 -2.100 3.300 -2L3.900 1.900C2.600 2.700 .6 2 -1.200 1.350Z" {k}/>'
      f'<path d="M2.300 -2.050L4.700 -1.950L7.300 -1.700C8.200 -1.600 8.200 -.75 7.300 -.7L4.700 -.6L2.500 -.6Z" {k}/>'
      f'<rect x="2" y="-.75" width="2.900" height="1.150" rx=".55" {k}/><rect x="2" y=".3" width="2.650" height="1.050" rx=".52" {k}/><rect x="1.900" y="1.250" width="2.250" height=".95" rx=".47" {k}/>'
      f'<path d="M-.2 -1.050C1 -1.300 2.300 -.9 3.500 -.35Q4 .2 3.300 .4C2.200 .3 1.200 .3 .2 .5" {k}/>'
      f'<path d="M4.700 -1.750V-1M6.200 -1.550V-1" fill="none" stroke="{LIN}" stroke-width=".16"/><rect x="-2" y="-1.250" width="1.500" height="2.500" fill="{p}"/>')
def aberta(p,L=2.6,leque=11):
    k=f'fill="{p}" stroke="{LIN}" stroke-width=".25" stroke-linejoin="round"'
    d=''.join(f'<rect x="1.500" y="{y-.42}" width="{L*c+.9:.2f}" height=".84" rx=".42" transform="rotate({n*leque} 1 0)" {k}/>' for n,y,c in ((-1.5,-.55,.88),(-.5,-.2,1),(.5,.2,.95),(1.5,.55,.75)))
    return d+f'<path d="M.2 -1C.6 -2 1.300 -2.700 2.200 -2.900Q2.900 -2.700 2.500 -2.200C2 -1.900 1.800 -1.500 1.700 -.9Z" {k}/><path d="M-.8 -1C.4 -1.300 1.500 -1.350 2.300 -1.100Q2.700 0 2.300 1.150C1.400 1.400 .3 1.200 -.8 1Z" {k}/><rect x="-1.500" y="-.88" width="1.200" height="1.760" fill="{p}"/>'
PM='#e8b48c'
r('<circle cx="-22.400" cy="-28.600" r="2.150" fill="#7a3a26"/><path d="M-23 -29.200L-27.600 -30.300" stroke="#7a3a26" stroke-width="2.250" fill="none"/>','')
r('<circle cx="-22.400" cy="-28.600" r="1.750" fill="#e8b48c"/><path d="M-23 -29.200L-27.600 -30.300" stroke="#e8b48c" stroke-width="1.450" fill="none"/>',f'<g transform="translate(-22 -28.600) rotate(10) scale(-1.150 1.150)">{aponta(PM)}</g>')
r('<circle cx="16" cy="-10.800" r="1.700" fill="#e8b48c"/>',f'<g transform="translate(15.400 -11.700) rotate(38) scale(1.150)">{aberta(PM,1.7,9)}</g>')
HOMEM=inocente(); PH='#eebd97'
def h(a,b):
    global HOMEM
    assert HOMEM.count(a)==1,a; HOMEM=HOMEM.replace(a,b)
h(f'<circle cx="13.500" cy="-22.800" r="1.500" fill="{PH}"/>',f'<g transform="translate(13.200 -23.100) rotate(38) scale(.95)">{aberta(PH,2.3,13)}</g>')
h(f'<path d="M-1.800 -30.800L1 -32" stroke="{PH}" stroke-width="1.900"/>',f'<g transform="translate(-1.300 -31) rotate(-22) scale(.9)">{aberta(PH,2.2,7)}</g>')
MS=M
sil=re.sub(r'(fill|stroke)="#[0-9a-f]{6}"',lambda m:f'{m[1]}="{C}"',MS); sil=re.sub(r' opacity="[^"]*"','',sil)
SX,SY,s=57,167,1.27
sombra=f'<g opacity=".86"><g transform="translate({SX} {SY}) rotate({INC}) scale({-s} {s})">{sil}</g></g>'
# cruzeta mais inclinada
# na menina, cabelo com mechas soltas; na sombra, o contorno se fecha em chifre
MECHAS='M4.300 -41.500C6.800 -43.500 6.600 -47.500 5.400 -51.800C7.400 -50 8.400 -48.300 8.900 -46.500C9.300 -49.500 9 -52.500 8.300 -55.800C10.800 -53 12 -50 12.200 -47C13.400 -48.800 14.300 -50.800 14.800 -53C16.300 -47 14.500 -39 6.300 -36.600Z'
r(SOBE,MECHAS,2)
FIO='<path d="M6.800 -39.500C9.300 -42 9.800 -45 9.700 -49M7.600 -38.800C11 -41 12.600 -44 13.200 -47.500" fill="none" stroke="#6d4431" stroke-width=".55"/>'
r('<path d="M-1.700 -31H1.700V-27H-1.700Z"','<g transform="translate(0 -30) scale(.84) translate(0 30)">'+FIO+esp(FIO)+'</g><path d="M-1.700 -31H1.700V-27H-1.700Z"')
mao=mao.replace('M24 101L70 97','M25 104L68 92.500'); 
a,b,c=gg(16,-12.5),gg(0,-40.7),gg(-22,-30)
fios=f'<path d="M26 104.500C19 118 34 134 {a[0]-3:.1f} 146S{a[0]+2:.1f} 156 {a[0]:.1f} {a[1]:.1f}"/><path d="M46 99L{b[0]:.1f} {b[1]:.1f}"/><path d="M67 93.500L{c[0]:.1f} {c[1]:.1f}"/>'
mov='''<g fill="none" stroke="#fff0d6" stroke-width=".8" stroke-linecap="round" opacity=".8"><path d="M20.500 97Q17.500 102 19.500 107.500M16.500 98.500Q14.300 102.500 15.700 106.500M72.500 86.500Q75.500 91 73.500 96.500M76.500 87.500Q78.800 91.500 77.300 95.500M54 71.500Q57.500 74 57.500 78M56.500 68.500Q61.500 72 61.500 77.500"/>
<path d="M7.500 143V153M11.500 137V148M66 171V178M70 167V175M74 172V177"/></g>'''
corpo=f'''<defs><radialGradient id="p" gradientUnits="userSpaceOnUse" cx="{HX-8}" cy="140" r="122"><stop stop-color="#fff0c9"/><stop offset=".34" stop-color="#f3c77f"/><stop offset=".64" stop-color="#b4623c"/><stop offset=".85" stop-color="#5f1c1d"/><stop offset="1" stop-color="#3a1014"/></radialGradient>
<radialGradient id="q" gradientUnits="userSpaceOnUse" cx="{HX}" cy="{FL}" r="60" gradientTransform="translate(0 {FL*.75}) scale(1 .25)"><stop stop-color="#d98a4c"/><stop offset="1" stop-color="#2a0c10"/></radialGradient></defs>
<rect x="-1" y="-1" width="145" height="{WY+1}" fill="url(#p)"/><rect x="-1" y="{WY}" width="145" height="50" fill="#2a0c10"/><rect x="-1" y="{WY}" width="145" height="26" fill="url(#q)"/>
{sombra}<ellipse cx="{MX+2}" cy="{FL+5}" rx="21" ry="2" fill="#0d0304" opacity=".8"/><ellipse cx="{HX}" cy="{FL+.3}" rx="12" ry="1.700" fill="#160506" opacity=".55"/>
<g transform="translate({HX} {FL}) scale(1.62)">{HOMEM}</g><g stroke="#fff3d8" stroke-width=".55" fill="none">{fios}</g>{mao}{mov}<g transform="translate({MX} {GY}) rotate({INC}) scale(-1.1 1.1)">{M}</g>'''+bloco('#fff0d6',y=22)+tx(11.6,197.5,6.4,AU,'#ffe9c4')+tx(11.6,203,4.1,'Advogado · Especialista em Direito Penal e Processual Penal','#f0cf9f')
H=f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>
@font-face{{font-family:G;src:url(../fontes/eb-garamond-latin-500-normal.woff2);font-weight:500}}
@page{{size:140mm 210mm;margin:0}}*{{margin:0}}html{{background:#3a1014}}body{{width:141mm;height:210mm;overflow:hidden;-webkit-print-color-adjust:exact}}
svg{{display:block;width:140mm;height:210mm;overflow:visible}}text{{font-family:G;font-weight:500}}</style><svg viewBox="0 0 140 210" xmlns="http://www.w3.org/2000/svg">{corpo}</svg></html>'''
(D/'capa-F.html').write_text(H,encoding='utf8'); (D.parent/'capa.html').write_text(H.replace('../fontes/','fontes/'),encoding='utf8')
JS="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:529,height:794},deviceScaleFactor:2.4});await p.goto('file://%s/capa-F.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/capa-F.png'});await b.close()})()"%(D,D)
subprocess.run(['node','-e',JS],check=True)

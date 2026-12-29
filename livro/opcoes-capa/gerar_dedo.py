"""Capas E1 (sombra projetada) e E2 (sem demônio). Uso: python3 gerar_dedo.py"""
import pathlib,subprocess
from PIL import Image,ImageDraw,ImageFont
D=pathlib.Path(__file__).resolve().parent
src=(D/'gerar_fantoche.py').read_text(encoding='utf8')
exec(src[:src.index('CX,FL=')].replace('__file__','str(D/"x")'))
# braço que o fio levanta: agora aponta
BE='M-5 -25.600L-13.500 -26.500L-22 -28.600'
M=menina()
def r(a,b):
    global M
    assert M.count(a)==1,a; M=M.replace(a,b)
r('<circle cx="-16.700" cy="-34.600" r="1.800" fill="#e8b48c"/>','<circle cx="-22.400" cy="-28.600" r="1.750" fill="#e8b48c"/><path d="M-23 -29.200L-27.600 -30.300" stroke="#e8b48c" stroke-width="1.450" fill="none"/>')
r('<g fill="none" stroke="#e8b48c" stroke-width="2.700">',f'<path d="{BE}" fill="none" stroke="#7a3a26" stroke-width="3.500"/><circle cx="-22.400" cy="-28.600" r="2.150" fill="#7a3a26"/><path d="M-23 -29.200L-27.600 -30.300" stroke="#7a3a26" stroke-width="2.250" fill="none"/><g fill="none" stroke="#e8b48c" stroke-width="2.700">')
r('<path d="M-5 -25.600L-9 -24"','<path d="M-5 -25.600L-9.500 -26"')
r('M-1.300 -33q1.300 1 2.600 0','M-1 -32.800h2')
PELE='#f3d0b0'; CONT='#b98563'
def dedo(d,w=3.1): return f'<path d="{d}" stroke="{CONT}" stroke-width="{w+.7}"/><path d="{d}" stroke="{PELE}" stroke-width="{w}"/>'
mao=f'''<g fill="none" stroke-linecap="round" stroke-linejoin="round">
{dedo('M27 75.500C35 72.500 43 73 48.500 77.500',2.5)}{dedo('M29 77C38 74.500 45.500 77 49.500 83',2.8)}{dedo('M30 79C39 77.500 45 81 47.800 88',3)}
<path d="M46 87.500V99" stroke="#8f5628" stroke-width="2.200"/><path d="M24 101L70 97" stroke="#b9783f" stroke-width="2.800"/>
{dedo('M23 84C30 90.500 37 92.500 44.200 91.500',3.1)}
<path d="M9 72.500C17 70 25 71.500 31 75.500C35 78.500 34.500 83 30.500 85C24 87.500 16 85.500 9 83.500Z" fill="{PELE}" stroke="{CONT}" stroke-width=".7"/>
{dedo('M30 81C38 79.500 42.500 83.500 45.300 90.300',3.1)}<path d="M26.500 78.500C29 77.700 31.500 78.500 33 80.500" stroke="{PELE}" stroke-width="4"/>
<path d="M44.700 88.600L46 91.300" stroke="#fbe6d3" stroke-width="1.100"/></g>
<path d="M-2 67L9.500 70.500L10.500 86L-2 88Z" fill="#8d8a86"/><path d="M8.600 70L12.200 71L13 85.400L9.400 86.400Z" fill="#f4eee2"/>'''
def inocente():
    pe,ca,cam,cal='#eebd97','#4a2f22','#fdfaf2','#3f5873'
    return f'''<g stroke-linecap="round" stroke-linejoin="round"><ellipse cx="-3.600" cy="-.7" rx="2.900" ry="1.200" fill="#2b1d18"/><ellipse cx="3.600" cy="-.7" rx="2.900" ry="1.200" fill="#2b1d18"/>
<path d="M-5.100 -21.500H5.100L4.900 -1.200H1.500L0 -17L-1.500 -1.200H-4.900Z" fill="{cal}"/>
<path d="M9.200 -27L13 -23.300" stroke="{pe}" stroke-width="2.200" fill="none"/><circle cx="13.500" cy="-22.800" r="1.500" fill="{pe}"/>
<path d="M-1.500 -40H1.500V-35H-1.500Z" fill="#d9a27b"/><path d="M-6.400 -35.300Q-3 -37 -1.800 -37.300L0 -35.600L1.800 -37.300Q3 -37 6.400 -35.300L5.300 -20.800H-5.300Z" fill="{cam}"/><path d="M0 -35.600V-21" stroke="#d9cdb8" stroke-width=".4"/>
<path d="M5.700 -34.300L9.200 -27" stroke="{cam}" stroke-width="3" fill="none"/><path d="M-5.700 -34.300L-8.600 -27.500L-6 -28.700" stroke="#cfc3ae" stroke-width="3.500" fill="none"/><path d="M-5.700 -34.300L-8.600 -27.500L-5.400 -29" stroke="{cam}" stroke-width="2.900" fill="none"/><path d="M-5 -29.200L-1.400 -30.900" stroke="{pe}" stroke-width="2.100" fill="none"/><path d="M-1.800 -30.800L1 -32" stroke="{pe}" stroke-width="1.900"/>
<ellipse cy="-43" rx="3.300" ry="4.100" fill="{pe}"/><path d="M-3.500 -42.500C-4.300 -49.200 4.300 -49.200 3.500 -42.500C3 -44.600 2 -45.300 0 -45.300C-2 -45.300 -3 -44.600 -3.500 -42.500Z" fill="{ca}"/>
<circle cx="-1.350" cy="-42.700" r=".38" fill="#2b1d18"/><circle cx="1.350" cy="-42.700" r=".38" fill="#2b1d18"/><path d="M-2.200 -43.700L-.8 -44.200M2.200 -43.700L.8 -44.200M-.9 -40.500Q0 -41 .9 -40.500" stroke="{ca}" stroke-width=".35" fill="none"/></g>'''
S1,S2='Como defender o inocente quando a','palavra da vítima é a principal prova'
MX,HX,FL,WY=40,110.5,184,173
CH='M2.500 -41C5.500 -41.500 7.600 -43.300 7.600 -48C10.600 -42.500 9 -38 5 -35.800Z'
def gg(x,y): return MX-x*1.1,FL+y*1.1
fios=''.join(f'<path d="M{a} {b}L{p[0]:.1f} {p[1]:.1f}"/>' for (a,b),p in [((25,100.8),gg(16,-12.5)),((46,99),gg(0,-40.700)),((69,97),gg(-22,-30))])
# sombra: a mesma pose da menina, projetada na parede; as maria-chiquinhas viram chifres
C='#2b0910'; s=1.5
sombra=f'''<g opacity=".84"><path d="M{MX-20} {FL}L{MX+8-20.5*s} {WY}H{MX+8+20.5*s}L{MX+21} {FL}Z" fill="{C}"/>
<g transform="translate({MX+8} {WY}) scale({-s} {s})" fill="{C}"><path d="{SAIA}"/><rect x="-1.800" y="-32" width="3.600" height="5"/><circle cy="-36.300" r="5.700"/><path d="{CH}"/>{esp(f'<path d="{CH}"/>')}
<g fill="none" stroke="{C}" stroke-linecap="round" stroke-linejoin="round"><path d="{BE}" stroke-width="3.200"/><path d="M-22 -28.800L-28.500 -30.500" stroke-width="1.300"/></g><circle cx="-22.400" cy="-28.600" r="2"/></g></g>'''
def capa(com):
    sb=sombra if com else ''
    return f'''<defs><radialGradient id="p" gradientUnits="userSpaceOnUse" cx="{HX-3}" cy="142" r="118"><stop stop-color="#fff0c9"/><stop offset=".3" stop-color="#f3c77f"/><stop offset=".62" stop-color="#b4623c"/><stop offset=".84" stop-color="#5f1c1d"/><stop offset="1" stop-color="#3a1014"/></radialGradient>
<radialGradient id="q" gradientUnits="userSpaceOnUse" cx="{HX}" cy="{FL}" r="60" gradientTransform="translate(0 {FL*.75}) scale(1 .25)"><stop stop-color="#d98a4c"/><stop offset="1" stop-color="#2a0c10"/></radialGradient></defs>
<rect x="-1" y="-1" width="145" height="{WY+1}" fill="url(#p)"/><rect x="-1" y="{WY}" width="145" height="50" fill="#2a0c10"/><rect x="-1" y="{WY}" width="145" height="26" fill="url(#q)"/>
{sb}<ellipse cx="{MX}" cy="{FL+1.5}" rx="27" ry="2.500" fill="#160506" opacity=".7"/><ellipse cx="{HX}" cy="{FL+.3}" rx="12" ry="1.700" fill="#160506" opacity=".55"/>
<g transform="translate({HX} {FL}) scale(1.62)">{inocente()}</g><g stroke="#fff3d8" stroke-width=".5">{fios}</g>{mao}<g transform="translate({MX} {FL}) scale(-1.1 1.1)">{M}</g>'''+bloco('#fff0d6',y=22)+tx(11.6,203.5,6.4,AU,'#ffe9c4')
for k,c in (('E1',True),('E2',False)):
    (D/f'capa-{k}.html').write_text(f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>
@font-face{{font-family:G;src:url(../fontes/eb-garamond-latin-500-normal.woff2);font-weight:500}}
@page{{size:140mm 210mm;margin:0}}*{{margin:0}}html{{background:#3a1014}}body{{width:141mm;height:210mm;overflow:hidden;-webkit-print-color-adjust:exact}}
svg{{display:block;width:140mm;height:210mm;overflow:visible}}text{{font-family:G;font-weight:500}}</style><svg viewBox="0 0 140 210" xmlns="http://www.w3.org/2000/svg">{capa(c)}</svg></html>''',encoding='utf8')
JS="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:529,height:794},deviceScaleFactor:2.4});for(const k of ['E1','E2']){await p.goto('file://%s/capa-'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/capa-'+k+'.png'})}await b.close()})()"%(D,D)
subprocess.run(['node','-e',JS],check=True)
m=Image.new('RGB',(2*1000+150,1500+170),'#dcdcdc'); d=ImageDraw.Draw(m); ft=ImageFont.load_default(80)
for i,k in enumerate(('E1','E2')):
    X=50+i*1050; m.paste(Image.open(D/f'capa-{k}.png').convert('RGB').resize((1000,1500)),(X,50)); d.text((X+500,1610),k,fill='#222',font=ft,anchor='mm')
m.save(D/'comparacao-dedo.png')
# capa aprovada: E2
(D.parent/'capa.html').write_text((D/'capa-E2.html').read_text(encoding='utf8').replace('../fontes/','fontes/'),encoding='utf8')

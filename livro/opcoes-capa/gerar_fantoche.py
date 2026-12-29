"""Capa D: a menina, os fios e a sombra. Uso: python3 gerar_fantoche.py"""
import pathlib,subprocess,re
D=pathlib.Path(__file__).resolve().parent
src=(D/'gerar_ceu_inferno.py').read_text(encoding='utf8')
exec(src[:src.index('op={}')].replace('__file__','str(D/"x")'))   # reaproveita bloco(), asa_demo(), esp(), tx()
SAIA='M-5.600 -27.500Q0 -29.300 5.600 -27.500Q6.600 -22 5.200 -16.500C10 -13.500 18 -8 20.500 -2.500Q21.300 0 18 .3Q0 2.200 -18 .3Q-21.300 0 -20.500 -2.500C-18 -8 -10 -13.500 -5.200 -16.500Q-6.600 -22 -5.600 -27.500Z'
BE='M-5 -25.600L-12.500 -22.500L-16.500 -33.500'; BD='M5 -25.600L11.500 -18.500L15.500 -11.500'
CHIQ='M5.500 -40.500C10.500 -44 14 -39.500 12.600 -33.500C12 -30.500 10.500 -29 9.600 -28.200C9.800 -32 8.500 -36 5.500 -37.500Z'
def menina():
    pele,cab,ves,som='#e8b48c','#3b2117','#f4b63f','#d99723'
    return f'''<g stroke-linecap="round" stroke-linejoin="round">
<g transform="translate(0 -30) scale(.84) translate(0 30)"><path d="{CHIQ}" fill="{cab}"/>{esp(f'<path d="{CHIQ}" fill="{cab}"/>')}</g><path d="M-1.700 -31H1.700V-27H-1.700Z" fill="#d89d74"/>
<g fill="none" stroke="{pele}" stroke-width="2.700"><path d="{BE}"/></g><circle cx="-16.700" cy="-34.600" r="1.800" fill="{pele}"/>
<ellipse cx="-6" cy=".3" rx="3.600" ry="2.300" fill="#7a2a22"/><ellipse cx="6" cy=".3" rx="3.600" ry="2.300" fill="#7a2a22"/>
<path d="{SAIA}" fill="{ves}"/><path d="M-4 -15Q-7 -8 -11 -1.500M0 -15V-1M4 -15Q7 -8 11 -1.500" fill="none" stroke="{som}" stroke-width=".6"/><path d="M-5.300 -16.500Q0 -15 5.300 -16.500" fill="none" stroke="#fff6e0" stroke-width="1.300"/>
<path d="M-3.600 -28.200Q0 -24.500 3.600 -28.200" fill="#fff6e0"/>
<path d="M-5 -25.600L-9 -24" fill="none" stroke="{ves}" stroke-width="4.200"/>
<g transform="translate(0 -30) scale(.84) translate(0 30)"><circle cy="-36.500" r="6.300" fill="{pele}"/><path d="M-6.500 -36C-7.500 -46 7.500 -46 6.500 -36C5 -38.500 2.500 -40 0 -40.200C-2.500 -40 -5 -38.500 -6.500 -36Z" fill="{cab}"/>
<circle cx="6.300" cy="-39" r="1.100" fill="#c5301f"/><circle cx="-6.300" cy="-39" r="1.100" fill="#c5301f"/>
<path d="M-3.300 -35.600q.9 .8 1.800 0M1.500 -35.600q.9 .8 1.800 0M-1.300 -33q1.300 1 2.600 0" fill="none" stroke="{cab}" stroke-width=".45"/>
<circle cx="-3.700" cy="-33.900" r=".9" fill="#dd8468" opacity=".6"/><circle cx="3.700" cy="-33.900" r=".9" fill="#dd8468" opacity=".6"/></g>
<g transform="translate(20 -5.200)" fill="#9c6236"><circle cx="-2.900" cy="-8.600" r="1.500"/><circle cx="2.900" cy="-8.600" r="1.500"/><ellipse cy="0" rx="4.400" ry="4.900"/><circle cy="-6" r="3.700"/><ellipse cx="-3.600" cy="4.400" rx="2.100" ry="1.700"/><ellipse cx="3.600" cy="4.400" rx="2.100" ry="1.700"/><ellipse cx="4.200" cy="-1" rx="1.500" ry="2.600" transform="rotate(-25 4.200 -1)"/><ellipse cy="-5" rx="1.700" ry="1.300" fill="#d8a878"/><circle cx="-1.400" cy="-6.800" r=".45" fill="#2a1510"/><circle cx="1.400" cy="-6.800" r=".45" fill="#2a1510"/><circle cy="-5.400" r=".5" fill="#2a1510"/></g>
<path d="{BD}" fill="none" stroke="{pele}" stroke-width="2.700"/><path d="M5 -25.600L8.200 -22" fill="none" stroke="{ves}" stroke-width="4.200"/><circle cx="16" cy="-10.800" r="1.700" fill="{pele}"/></g>'''
CH='M2.500 -41.500C7 -42.500 10.500 -45.500 10.300 -52.500C14.500 -45 12 -38.500 6 -35.500Z'
def garra(x,y,a): return f'<g transform="translate({x} {y}) rotate({a})"><path d="M-2.200 1Q-4.500 -3 -3.600 -7Q-2 -4 -.9 -2.300Q-.8 -6 0 -8.500Q.8 -6 .9 -2.300Q2 -4 3.600 -7Q4.500 -3 2.200 1Z"/></g>'
def sombra(c):
    asas=f'<g transform="translate(0 6) scale(.74 .74)">{asa_demo(c,"#8c1712")}{esp(asa_demo(c,"#8c1712"))}</g>'
    return asas+f'''<g fill="{c}"><path d="{SAIA}"/><rect x="-1.800" y="-31" width="3.600" height="4"/><circle cy="-36.500" r="6.500"/><path d="{CH}"/>{esp(f'<path d="{CH}"/>')}
</g>
<path d="M-4 -37.800L-1.200 -36.400Q-2.800 -35 -4 -37.800ZM4 -37.800L1.200 -36.400Q2.800 -35 4 -37.800Z" fill="#ffd27a"/>'''
CX,FL=66,183; G=1.1; S=1.62; SY=FL-9
def g(x,y): return CX+x*G,FL+y*G
BY=86                                               # altura da cruzeta
fios=''.join(f'<path d="M{a} {b}L{x:.1f} {y:.1f}"/>' for (a,b),(x,y) in [((44,BY+2.6),g(-16.7,-36)),((66,BY+2),g(0,-40.700)),((88,BY-1.6),g(16,-12))])
mao=f'''<g><path d="M44 {BY+2.500}L88 {BY-2}" stroke="#b9783f" stroke-width="3" stroke-linecap="round"/><path d="M62.500 {BY-8}L69.500 {BY+9}" stroke="#8f5628" stroke-width="2.600" stroke-linecap="round"/>
<g fill="#0e0809"><path d="M143 62L108 71.500Q104 73 105 77L108 90Q109.500 93.500 113 92.500L143 86Z"/></g><path d="M107 71.500L111 92.800" stroke="#f3e3c6" stroke-width="2.200"/>
<path d="M108 73.500C100 71 88 72 80 74.500C74 76 72 79 74 82L78 89C82 92.500 98 93 110 90.500Z" fill="#2a1618"/>
<g stroke="#2a1618" stroke-width="5" stroke-linecap="round"><path d="M75 77.500L70.500 87.500"/><path d="M80.500 77L76.500 89.500"/><path d="M86 78L82.500 90"/><path d="M91 80L88.500 90"/></g>
<g stroke="#5a3034" stroke-width=".6" stroke-linecap="round"><path d="M77.800 79L73.700 88"/><path d="M83.300 79.500L79.700 90"/><path d="M88.600 81L85.700 90.500"/></g></g>'''
corpo=f'''<defs><radialGradient id="p" gradientUnits="userSpaceOnUse" cx="{CX}" cy="146" r="100"><stop stop-color="#f9e3b6"/><stop offset=".44" stop-color="#e2a867"/><stop offset=".74" stop-color="#7a2a22"/><stop offset="1" stop-color="#3a1014"/></radialGradient></defs>
<rect x="-1" y="-1" width="145" height="215" fill="#3a1014"/><rect x="-1" y="-1" width="145" height="{SY+1}" fill="url(#p)"/><rect x="-1" y="{SY}" width="145" height="50" fill="#240a0d"/>
<ellipse cx="{CX}" cy="{FL+1}" rx="50" ry="6.500" fill="#7a2a22" opacity=".75"/>
<g transform="translate({CX} {SY}) scale({S} {S*.9})">{sombra('#b3201a')}</g>
<ellipse cx="{CX+2}" cy="{FL+1.500}" rx="27" ry="2.600" fill="#160506" opacity=".7"/>
<g stroke="#fff3d8" stroke-width=".5">{fios}</g>{mao}<g transform="translate({CX} {FL}) scale({G})">{menina()}</g>'''
corpo+=bloco('#fff0d6',y=24)+tx(11.6,203.5,6.4,AU,'#ffe9c4')
(D/'capa-D.html').write_text(f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>
@font-face{{font-family:G;src:url(../fontes/eb-garamond-latin-500-normal.woff2);font-weight:500}}
@page{{size:140mm 210mm;margin:0}}*{{margin:0}}html{{background:#3a1014}}body{{width:141mm;height:210mm;overflow:hidden;-webkit-print-color-adjust:exact}}
svg{{display:block;width:140mm;height:210mm;overflow:visible}}text{{font-family:G;font-weight:500}}</style><svg viewBox="0 0 140 210" xmlns="http://www.w3.org/2000/svg">{corpo}</svg></html>''',encoding='utf8')
JS="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:529,height:794},deviceScaleFactor:2.4});await p.goto('file://%s/capa-D.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/capa-D.png'});await b.close()})()"%(D,D)
subprocess.run(['node','-e',JS],check=True)

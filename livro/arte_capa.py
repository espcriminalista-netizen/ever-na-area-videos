"""Gera capa.html: a voz acusadora se encurta e, onde ela termina, amanhece.
Uso: python3 arte_capa.py && python3 montar.py"""
import math,random,pathlib
random.seed(23)
N=15; X0=12; Y0=88; PASSO=6.75
out=[]; luz=[]
SX,SY,SR=100.5,Y0+(N-1)*PASSO,39.9            # sol: centro sobre a última linha (horizonte)
def raio(ini,base):
    """Linha calma que nasce onde a voz termina."""
    luz.append(f'<path d="M{ini:.1f} {base:.2f}L{ini+6:.1f} {base-.17:.2f}L143 {base-.17:.2f}V{base+.17:.2f}L{ini+6:.1f} {base+.17:.2f}Z"/>')
P=PASSO/2
for k in range(1,13):                       # faixas do sol: finas no alto, cheias no horizonte
    c=SY-k*P; e=P*(.97-.62*((k-1)/11)**1.1)
    luz.append(f'<rect x="{SX-SR}" y="{c+P/2-e/2:.2f}" width="{2*SR}" height="{e:.2f}" clip-path="url(#sol)"/>')
for i in range(N):
    u=i/(N-1); base=Y0+i*PASSO
    if i==N-1:
        raio(-7,base); continue
    fim=146-122*u**1.25+random.uniform(-5,5)*(u>0)*(u<.9)
    # sílabas: trechos com amplitude própria, separados por respiros
    x=X0; paths=[]
    while x<fim:
        larg=random.uniform(5,15)*(1-.45*u); amp=random.uniform(.7,2.5)*(1-.25*u)
        f=random.uniform(2.1,3.3); ph=random.random()*6
        pts=[]; q=x
        while q<=min(x+larg,fim):
            env=math.sin(math.pi*(q-x)/larg)**.8
            pts.append(f'{q:.2f} {base+amp*env*(math.sin(f*q+ph)*.75+.4*math.sin(2.3*f*q)):.2f}'); q+=.12
        if len(pts)>8: paths.append('M'+'L'.join(pts))
        prox=(x-X0)/(fim-X0)
        x+=larg+random.uniform(.8,1.8)+random.random()*9*u*prox+random.random()*3*u
    if i>=3:
        d=SY-base
        if d<SR:                            # a linha dá lugar ao sol e reaparece depois dele
            m=math.sqrt(SR*SR-d*d)
            luz.append(f'<rect x="{SX+m+1.6:.1f}" y="{base-.17:.2f}" width="60" height=".34"/>')
        else: raio(max(x,fim)+2.5,base)
    out.append(f'<path d="{"".join(paths)}" opacity="{1-.45*u:.2f}"/>')
html=f'''<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>
@font-face{{font-family:G;src:url(fontes/eb-garamond-latin-500-normal.woff2);font-weight:500}}
@page{{size:140mm 210mm;margin:0}}*{{margin:0}}html{{background:#4a1118}}body{{width:141mm;height:210mm;overflow:hidden;background:#4a1118;-webkit-print-color-adjust:exact}}
svg{{display:block;width:140mm;height:210mm;overflow:visible}}text{{font-family:G;font-weight:500}}
</style><svg viewBox="0 0 140 210" xmlns="http://www.w3.org/2000/svg"><rect x="-1" y="-1" width="145" height="215" fill="#4a1118"/>
<defs><clipPath id="sol"><circle cx="{SX}" cy="{SY}" r="{SR}"/></clipPath><radialGradient id="a" gradientUnits="userSpaceOnUse" cx="{SX}" cy="{SY}" r="84"><stop stop-color="#e8762f" stop-opacity=".75"/><stop offset=".45" stop-color="#b03a26" stop-opacity=".45"/><stop offset="1" stop-color="#4a1118" stop-opacity="0"/></radialGradient></defs><rect x="-1" y="70" width="145" height="{SY-70}" fill="url(#a)"/>
<g fill="none" stroke="#fff3dc" stroke-width=".55" stroke-linecap="round" stroke-linejoin="round">{"".join(out)}</g><g fill="#ffc24d">{"".join(luz)}</g>
<g fill="#fff3dc"><text x="11" y="29" font-size="17">O Limite</text><text x="11" y="51" font-size="25.5" letter-spacing="-.5">da Palavra</text>
<text x="11.6" y="63.5" font-size="6.2">Como desmascarar falsas memórias</text><text x="11.6" y="71" font-size="6.2">com respeito à suposta vítima</text>
<text x="128.4" y="200" font-size="6.4" text-anchor="end">Everton Douglas Silva Pereira</text></g></svg></html>'''
(pathlib.Path(__file__).parent/'capa.html').write_text(html,encoding='utf8')

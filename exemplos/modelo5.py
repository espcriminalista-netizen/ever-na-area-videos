import json
exec(open('modelo.py').read().split("R={}")[0])
src=open('modelo2.py').read(); exec(src[src.find('def game2'):src.find('\nR={}')])
src4=open('modelo4.py').read(); exec(src4[src4.find('UCL='):src4.find('CF=')])
# ---------- Champions: escanteios = média de escanteios TOTAIS nos jogos de cada time (apwin, 5 jogos), encolhida p/ média da liga
LAVG=9.54; KC=3
CT={'Betis':7.2,'Como':5.8,'Arsenal':8.0,'Real Madrid':9.8,'Dortmund':12.4,'Inter':11.6,'Liverpool':12.6,'Porto':8.0,'PSV':9.4,'Atletico':9.4}
def corn_tot(h,a,share=0.55):
    sh=lambda x:(5*x+KC*LAVG)/(5+KC)
    t=(sh(CT[h])+sh(CT[a]))/2
    return dict(home=round(t*share,2),away=round(t*(1-share),2),total=round(t,2),o85=over(t,8.5),o95=over(t,9.5),o105=over(t,10.5))
N=dict(h_att=1,h_def=1,a_att=1,a_def=1)
G=[('BET-COM','Betis','Como',dict(N,h_att=0.98,a_att=0.92)),
   ('ARS-RMA','Arsenal','Real Madrid',dict(N,h_att=0.95,a_att=0.96)),
   ('BVB-INT','Dortmund','Inter',dict(h_att=0.97,h_def=1.02,a_att=0.97,a_def=1.05)),
   ('LIV-POR','Liverpool','Porto',dict(N,h_att=0.96)),
   ('PSV-ATM','PSV','Atletico',dict(N,h_att=0.92,a_att=0.95))]
R={}
for gid,h,a,adj in G:
    R[gid]=dict(goals=game2(avg,h,a,T,adj),corners=corn_tot(h,a))
# ---------- Palmeiras x Toluca (campo neutro, Doha)
BR=[76,64,63,57,54,57,58,48,52,46,44,44,47,44,42,42,48,44,42,37]
br_avg=sum(BR)/(20*38)
mx_avg=455/(18*17)
pal_att=(64/38)/br_avg; pal_def=(30/38)/br_avg
tol_att=(35/17)/mx_avg; tol_def=(23/17)/mx_avg
NEUTRAL=1.30  # média por time num jogo entre campeões continentais (premissa)
FAT=0.95      # Palmeiras: final da Copa do Brasil no domingo + viagem ao Catar
LIGA=1.05     # força maior do Brasileirão vs Liga MX (premissa conservadora)
lp=NEUTRAL*pal_att*tol_def*FAT*LIGA
lt=NEUTRAL*tol_att*pal_def/LIGA
M=[[pois(i,lp)*pois(j,lt) for j in range(11)] for i in range(11)]
H=sum(M[i][j] for i in range(11) for j in range(11) if i>j);D=sum(M[i][i] for i in range(11));A=1-H-D
o25=sum(M[i][j] for i in range(11) for j in range(11) if i+j>=3);btts=sum(M[i][j] for i in range(1,11) for j in range(1,11))
top=sorted(((M[i][j],f'{i}x{j}') for i in range(7) for j in range(7)),reverse=True)[:5]
ecard=60/30+17/10
R['PAL-TOL']=dict(goals=dict(avg=NEUTRAL,lh=round(lp,2),la=round(lt,2),H=H,D=D,A=A,o25=o25,btts=btts,top=[(s,round(p*100,1)) for p,s in top]),
  cards=dict(exp=round(ecard,2),o35=over(ecard,3.5),o45=over(ecard,4.5),o55=over(ecard,5.5)))
print('br_avg',round(br_avg,3),'mx_avg',round(mx_avg,3),'pal',round(pal_att,2),round(pal_def,2),'tol',round(tol_att,2),round(tol_def,2))
def pct(x): return round(x*100)
for k,v in R.items():
    g=v['goals']
    s=f"{k} λ {g['lh']} {g['la']} | {pct(g['H'])} {pct(g['D'])} {pct(g['A'])} | O2.5 {pct(g['o25'])} BTTS {pct(g['btts'])} | {g['top'][:3]}"
    if 'corners' in v: c=v['corners']; s+=f" | esc {c['home']} {c['away']} {c['total']} {pct(c['o85'])} {pct(c['o95'])} {pct(c['o105'])}"
    if 'cards' in v: c=v['cards']; s+=f" | cart {c['exp']} {pct(c['o35'])} {pct(c['o45'])} {pct(c['o55'])}"
    print(s)
json.dump(R,open('modelo_0912.json','w'),indent=1,default=float)

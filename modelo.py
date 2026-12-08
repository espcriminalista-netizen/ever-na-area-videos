import json, math
from math import exp, factorial
def pois(k,l): return exp(-l)*l**k/factorial(k)
# La Liga table after 14 (101greatgoals), PL table after 12
LL={'Barcelona':(14,56,16),'Atletico':(14,29,12),'RealMadrid':(14,34,13),'Betis':(14,21,17),'Sevilla':(14,22,22),'RealSociedad':(14,25,27),'Racing':(14,23,33),'Athletic':(13,19,15),'Alaves':(14,20,19),'Villarreal':(14,21,19),'Espanyol':(14,14,14),'Osasuna':(14,14,24),'Depor':(14,17,22),'Rayo':(13,16,22),'Celta':(14,12,14),'Valencia':(14,10,21),'Getafe':(14,8,21),'Levante':(14,18,25),'Elche':(14,17,24),'Malaga':(14,12,28)}
PL={'Arsenal':(12,19,9),'City':(12,24,16),'Brighton':(12,26,10),'Liverpool':(12,19,11),'Bournemouth':(12,20,15),'Brentford':(12,24,11),'Leeds':(12,17,9),'Tottenham':(12,14,11),'Hull':(12,16,13),'Everton':(12,13,15),'Chelsea':(12,22,23),'Newcastle':(12,16,18),'Villa':(12,16,19),'Forest':(12,12,17),'Ipswich':(12,17,24),'Coventry':(12,13,24),'Fulham':(12,12,15),'Sunderland':(12,8,19),'ManUtd':(12,14,27),'Palace':(12,14,30)}
def lgavg(T): g=sum(v[1] for v in T.values()); p=sum(v[0] for v in T.values()); return g/p
HOME,AWAY=1.12,0.89
def game(T,h,a,adj):
    avg=lgavg(T);ph,gfh,gah=T[h];pa,gfa,gaa=T[a]
    atth=gfh/ph/avg;defh=gah/ph/avg;atta=gfa/pa/avg;defa=gaa/pa/avg
    lh=avg*atth*defa*HOME*adj['h_att']*adj['a_def'];la=avg*atta*defh*AWAY*adj['a_att']*adj['h_def']
    M=[[pois(i,lh)*pois(j,la) for j in range(11)] for i in range(11)]
    H=sum(M[i][j] for i in range(11) for j in range(11) if i>j);D=sum(M[i][i] for i in range(11));A=1-H-D
    o25=sum(M[i][j] for i in range(11) for j in range(11) if i+j>=3);btts=sum(M[i][j] for i in range(1,11) for j in range(1,11))
    top=sorted(((M[i][j],f'{i}x{j}') for i in range(7) for j in range(7)),reverse=True)[:5]
    return dict(avg=round(avg,3),lh=round(lh,2),la=round(la,2),H=H,D=D,A=A,o25=o25,btts=btts,top=[(s,round(p*100,1)) for p,s in top])
def over(l,line): return 1-sum(pois(k,l) for k in range(int(line)+1))
def corners(hw,ha,aw,aa): ch=(hw+aa)/2;ca=(aw+ha)/2;t=ch+ca;return dict(home=round(ch,2),away=round(ca,2),total=round(t,2),o85=over(t,8.5),o95=over(t,9.5),o105=over(t,10.5))
def cards(ref,ta,tb): e=0.6*ref+0.4*(ta+tb);return dict(exp=round(e,2),o35=over(e,3.5),o45=over(e,4.5),o55=over(e,5.5))
R={}
R['RSO-RMA']=dict(goals=game(LL,'RealSociedad','RealMadrid',dict(h_att=0.97,h_def=1.03,a_att=0.94,a_def=1.0)),
  corners=corners(6.64,4.73,6.86,3.50),cards=cards(5.07,30/14,30/14))
R['MCI-LEE']=dict(goals=game(PL,'City','Leeds',dict(h_att=0.96,h_def=1.0,a_att=1.0,a_def=1.03)),
  corners=corners(6.27,4.0,4.4,3.69),cards=cards(4.6,19/12,23/12))
R['BRE-ARS']=dict(goals=game(PL,'Brentford','Arsenal',dict(h_att=0.88,h_def=1.05,a_att=0.94,a_def=1.03)),
  corners=corners(3.7,5.3,5.3,4.7),cards=cards(3.9,26/12,17/11))
R['BAR-ATM']=dict(goals=game(LL,'Barcelona','Atletico',dict(h_att=0.95,h_def=1.03,a_att=0.95,a_def=1.02)),
  corners=corners(5.9,2.9,5.2,5.9),cards=cards(4.77,23/14,34/14))
def pct(x): return round(x*100,1)
for k,v in R.items():
    g=v['goals'];c=v['corners'];cd=v['cards']
    print(k,'λ',g['lh'],g['la'],'| 1',pct(g['H']),'X',pct(g['D']),'2',pct(g['A']),'| O2.5',pct(g['o25']),'BTTS',pct(g['btts']),'| top',g['top'][:3])
    print('   esc',c['home'],c['away'],c['total'],'O8.5',pct(c['o85']),'O9.5',pct(c['o95']),'O10.5',pct(c['o105']),'| cart',cd['exp'],'O3.5',pct(cd['o35']),'O4.5',pct(cd['o45']),'O5.5',pct(cd['o55']))
json.dump(R,open('modelo.json','w'),indent=1,default=float)

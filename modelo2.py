import json
exec(open('modelo.py').read().split("R={}")[0])
SA={'Juventus':(13,19,15),'Sassuolo':(13,16,31)}
def game2(avg,h,a,T,adj):
    ph,gfh,gah=T[h];pa,gfa,gaa=T[a]
    atth=gfh/ph/avg;defh=gah/ph/avg;atta=gfa/pa/avg;defa=gaa/pa/avg
    lh=avg*atth*defa*HOME*adj['h_att']*adj['a_def'];la=avg*atta*defh*AWAY*adj['a_att']*adj['h_def']
    M=[[pois(i,lh)*pois(j,la) for j in range(11)] for i in range(11)]
    H=sum(M[i][j] for i in range(11) for j in range(11) if i>j);D=sum(M[i][i] for i in range(11));A=1-H-D
    o25=sum(M[i][j] for i in range(11) for j in range(11) if i+j>=3);btts=sum(M[i][j] for i in range(1,11) for j in range(1,11))
    top=sorted(((M[i][j],f'{i}x{j}') for i in range(7) for j in range(7)),reverse=True)[:5]
    return dict(avg=round(avg,3),lh=round(lh,2),la=round(la,2),H=H,D=D,A=A,o25=o25,btts=btts,top=[(s,round(p*100,1)) for p,s in top])
R={}
R['TOT-FUL']=dict(goals=game(PL,'Tottenham','Fulham',dict(h_att=0.95,h_def=1.0,a_att=0.95,a_def=1.04)),
  corners=corners(7.64,4.27,5.91,4.73),cards=cards(3.6,2.0,1.6))
R['JUV-SAS']=dict(goals=game2(1.55,'Juventus','Sassuolo',SA,dict(h_att=0.88,h_def=1.05,a_att=0.90,a_def=1.03)),
  corners=corners(8.3,3.8,3.9,5.8),cards=cards(2.6,1.4,1.4))
def pct(x): return round(x*100,1)
for k,v in R.items():
    g=v['goals'];c=v['corners'];cd=v['cards']
    print(k,'λ',g['lh'],g['la'],'| 1',pct(g['H']),'X',pct(g['D']),'2',pct(g['A']),'| O2.5',pct(g['o25']),'BTTS',pct(g['btts']),'| top',g['top'][:4])
    print('   esc',c['home'],c['away'],c['total'],'O8.5',pct(c['o85']),'O9.5',pct(c['o95']),'O10.5',pct(c['o105']),'| cart',cd['exp'],'O3.5',pct(cd['o35']),'O4.5',pct(cd['o45']),'O5.5',pct(cd['o55']))
json.dump(R,open('modelo.json','w'),indent=1,default=float)

import json
exec(open('modelo.py').read().split("R={}")[0])
src=open('modelo2.py').read(); exec(src[src.find('def game2'):src.find('\nR={}')])
UCL={'Real Madrid':(18,8),'PSG':(22,7),'Como':(20,6),'Barcelona':(18,7),'Liverpool':(17,10),'Betis':(10,6),'Arsenal':(9,4),'Man City':(14,9),'Sporting':(10,6),'Dortmund':(8,6),'Aston Villa':(12,7),'Inter':(10,6),'Brugge':(11,10),'Galatasaray':(9,9),'Bayern':(13,7),'Fenerbahce':(7,11),'Stuttgart':(7,6),'Atletico':(6,5),'Man Utd':(10,10),'Bodo':(5,9),'LASK':(10,10),'Porto':(7,7),'Leipzig':(8,12),'Villarreal':(9,14),'Roma':(12,10),'Shakhtar':(4,5),'Viking':(9,12),'Napoli':(8,13),'Lille':(6,11),'PSV':(4,9),'AEK':(5,12),'Feyenoord':(4,12),'Sabah':(5,14),'Lens':(5,19),'Slavia':(5,10),'Bratislava':(1,19)}
gf=sum(v[0] for v in UCL.values()); avg=gf/(36*5); print('avg',round(avg,3),'total',gf)
K=3  # jogos-fantasma na média (amostra de 5 jogos é pequena)
T={k:(5+K,v[0]+K*avg,v[1]+K*avg) for k,v in UCL.items()}
CF={'Barcelona':4.6,'Man City':7.2,'Aston Villa':6.2,'PSG':4.4,'Man Utd':4.2,'Leipzig':5.4,'Bayern':6.4,'Slavia':7.0,'Napoli':2.8,'Brugge':4.4,'Roma':4.2,'Sporting':3.2,'Villarreal':3.4,'Sabah':3.8,'AEK':2.6,'Galatasaray':3.4,'Viking':5.8,'Feyenoord':4.4}
LA=9.7/2
N=dict(h_att=1,h_def=1,a_att=1,a_def=1)
G=[('BAR-MCI','Barcelona','Man City',N),('AVL-PSG','Aston Villa','PSG',dict(N,a_att=0.93)),('MUN-RBL','Man Utd','Leipzig',N),
   ('BAY-SLA','Bayern','Slavia',N),('NAP-BRU','Napoli','Brugge',N),('ROM-SCP','Roma','Sporting',N),
   ('VIL-SAB','Villarreal','Sabah',N),('AEK-GAL','AEK','Galatasaray',N),('VIK-FEY','Viking','Feyenoord',N)]
R={}
for gid,h,a,adj in G:
    R[gid]=dict(goals=game2(avg,h,a,T,adj),corners=corners(CF[h],LA,CF[a],LA))
def pct(x): return round(x*100)
for k,v in R.items():
    g=v['goals'];c=v['corners']
    print(k,'λ',g['lh'],g['la'],'|',pct(g['H']),pct(g['D']),pct(g['A']),'| O2.5',pct(g['o25']),'BTTS',pct(g['btts']),'|',g['top'][:3],'| esc',c['home'],c['away'],c['total'],pct(c['o85']),pct(c['o95']),pct(c['o105']))
json.dump(R,open('modelo_0812.json','w'),indent=1,default=float)

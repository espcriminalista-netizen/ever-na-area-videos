import json, wave, numpy as np
P=json.load(open('plan.json'));BL=P['blocks']
for _b in BL:
    while _b['P'] and len(_b['P'])<4:
        _l=_b['P'][-1];_b['P'].append(min(_l+1.2,max(_l,_b['dur']-1.2)))
ST=[0]
for b in BL: ST.append(ST[-1]+b['dur'])
SR=48000;TOT=ST[-1];N=int(SR*TOT)+SR
mus=np.zeros(N);sfx=np.zeros(N);rng=np.random.default_rng(11)
exec(open('synth_body.py').read())
C=[60,64,67];G_=[55,59,62];Am=[57,60,64];F_=[53,57,60]
# upbeat bed: arp + kick/hat groove 120bpm
t=0;k=0;prog_=[C,G_,Am,F_]
while t<TOT-2.5:
    ch=prog_[k%4];pad(t,t+2.0,[n-12 for n in ch],0.025,0.2)
    for j in range(8): pluck(t+j*0.25,ch[[0,1,2,1,2,0,2,1][j]]+12,0.035,4)
    for j in range(4): kick(t+j*0.5,0.12,mus)
    for j in range(8):
        tt_=tt(0.04);add(mus,t+j*0.25+0.125,0.02*rng.standard_normal(len(tt_))*np.exp(-tt_*90))
    t+=2.0;k+=1
pad(TOT-2.5,TOT+0.3,C+[72],0.04)
# stadium ambience
amb=lp(rng.standard_normal(N),0.02)*0.5; mus+=amb*0.15*(0.7+0.3*np.sin(2*np.pi*0.05*np.arange(N)/SR))
def cheer(t0,d=2.5,vol=0.35):
    t_=tt(d);n=lp(rng.standard_normal(len(t_)),0.15);env=np.minimum(1,t_/0.3)*np.exp(-np.maximum(0,t_-0.6)*1.6);add(sfx,t0,vol*n*env*3)
for i,b in enumerate(BL):
    s0=ST[i]
    if i>0: whoosh(s0-0.15,0.4,0.25 if BL[i-1]['game']==b['game'] else 0.45)
    ty=b['type'];P0=b['P']
    if ty=='news':
        for j,lst in enumerate([b['data']['h'],b['data']['a']]):
            p1=P0[1] if len(P0)>1 else P0[0]+1.0
            t0=[p1, P0[2] if len(P0)>2 else min(b['dur']-2.2,p1+1.8)][j]
            for q in range(len(lst)): pop(s0+t0+0.25+q*0.45,0.18)
    if ty=='form':
        for j in range(2):
            for q in range(5): tick(s0+P0[j]+0.2+q*0.18,1500+q*120,0.07)
    if ty=='h2h':
        for q in range(len(b['data']['res'])): pop(s0+0.4+q*0.35,0.15)
        impact(s0+b['E'][0]-1.2,0.3)
    if ty in('goals','corners','cards','prob'):
        for q in range(12): tick(s0+(P0[0] if ty!='cards' else 0.8)+0.1+q*0.08,2200+q*40,0.04)
    if ty=='cards': pop(s0+b['E'][0]-2.5,0.25)
    if ty=='score':
        # efeito do placar SÓ depois que a voz termina (nunca junto da narração)
        import wave as _w
        endv=max(l['st']+_w.open(l['file']).getnframes()/_w.open(l['file']).getframerate() for l in b['lines'])
        tS=endv+0.15
        impact(s0+tS,0.5);cheer(s0+tS,1.6,0.3)
        for q,n_ in enumerate([72,76,79,84]): bell(s0+tS+0.05+q*0.07,note(n_),0.07)
    if ty=='intro': impact(s0+0.2,0.5);cheer(s0+0.2,2.0,0.25)
    if ty=='outro': impact(s0+0.1,0.5)
voc=np.zeros(N)
for i,b in enumerate(BL):
    for l in b['lines']:
        with wave.open(l['file']) as w: v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768.0
        add(voc,ST[i]+l['st'],v)
voc=voc/(np.abs(voc).max()+1e-9)*0.9
env=lp(np.abs(voc),0.0008);env=env/(env.max()+1e-9);dk=np.clip(env*4,0,1)
# efeitos quase mudos enquanto o Ever fala (-30 dB), trilha abaixa 60%
mix=0.8*mus*(1-0.6*dk)+0.8*sfx*(1-0.97*dk)+voc
mix=np.tanh(mix*1.1)/1.1;mix=mix[:int(SR*TOT)]
st=np.stack([mix,mix],1)
with wave.open('audio.wav','wb') as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(st,-1,1)*32000).astype(np.int16).tobytes())
print('ok',TOT)

import json, subprocess, wave, numpy as np
from kokoro_onnx import Kokoro
M=json.load(open('modelo_0912.json'))
src=open('roteiro_0912.py').read();exec(src[src.find('CL = '):src.find('def NOREF')])
def P(gid, tend):
    d = dict(M[gid]['goals']); d['tend'] = tend; return d
B=[]
B.append(('PAL-TOL','h2h',dict(title='TIME PARECIDO: FLAMENGO',res=['FLA 0x3 PAL · mai/26','PAL 1x1 FLA · nov/26'],sum='Estilo igual ao do Toluca'),['Palmeiras e Toluca no Intercontinental! Quem o Palmeiras já enfrentou que joga igual ao Toluca? O caderno do Ever responde: o Flamengo.', 'Posse alta e pressão lá em cima. E contra esse estilo o Verdão fez três a zero no Maracanã e um a um em novembro.']))
B.append(('PAL-TOL','prob',P('PAL-TOL','UNDER 2,5 GOLS (LEVE)'),['Poisson, em campo neutro: Palmeiras quarenta e oito por cento, empate vinte e seis, Toluca vinte e seis.', 'Mais de dois gols e meio: quarenta e seis por cento. Tendência leve de under.']))
B.append(('PAL-TOL','score',{'sh':2,'sa':1},['Placar do Ever: Palmeiras dois, Toluca um!']))
B.append((None,'cta',dict(kind='SHORT'),['Análise completa, com o que cada time precisa e a escalação provável, no vídeo do canal. Se inscreve!','Conteúdo informativo, não é palpite: pode dar zebra.']))
FX = ("aresample=48000,rubberband=pitch=1.03:formant=preserved,highpass=f=70,equalizer=f=200:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.5:g=2,"
      "acompressor=threshold=-20dB:ratio=3:attack=8:release=180:makeup=2,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse")
import re
def pron(s):
    s = re.sub(r"\bEver\b", "Éver", s)
    s = re.sub(r"\blikes?\b", "laique", s, flags=re.I)
    return s
k = Kokoro("/home/claude/tts/kokoro-v1.0.onnx", "/home/claude/tts/voices-v1.0.bin")
out = []; idx = 0
for bi, (gid, typ, data, phr) in enumerate(B):
    t = 0.35; P = []; E = []
    for s in phr:
        a, sr = k.create(pron(s), voice="pm_alex", speed=1.07, lang="pt-br")
        raw = f"narrs/pal_r{idx:03d}.wav"; fn = f"narrs/pal_n{idx:03d}.wav"
        with wave.open(raw, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1) * 32000).astype(np.int16).tobytes())
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", FX, "-ar", "48000", "-ac", "1", fn], check=True)
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fn]))
        P.append(round(t, 3)); E.append(round(t + d, 3)); idx += 1
        out_line = dict(file=fn, st=t, dur=d, txt=s)
        data.setdefault("_lines", []).append(out_line)
        t += d + 0.3
    out.append(dict(game=gid, type=typ, data={k2: v for k2, v in data.items() if k2 != "_lines"}, dur=round(E[-1] + 0.6 + (1.8 if typ == 'score' else 0), 3), P=P, E=E, texts=phr, lines=data["_lines"]))
json.dump(dict(G=G, blocks=out), open("plan_s_pal.json", "w"), ensure_ascii=False, indent=1, default=float)
open("tl_s_pal.js", "w").write("window.PLAN=" + json.dumps(dict(G=G, blocks=[{k2: v for k2, v in b.items() if k2 != 'lines'} for b in out]), ensure_ascii=False, default=float) + ";")
print(len(out), "blocos", round(sum(b["dur"] for b in out), 1), "s")

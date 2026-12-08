# Estúdio do Ever na Área (teste)

Código que produz os vídeos do canal Ever na Área (@evernaarea). Vídeos prontos NÃO ficam aqui.

## Começar numa conversa nova
1. `git clone -b estudio https://github.com/espcriminalista-netizen/ever-na-area-videos estudio && cd estudio && sh setup.sh`
2. Pesquisa e modelo: copiar `exemplos/modelo5.py` (Poisson; usa `modelo.py`, `modelo2.py` e a tabela da Champions em `exemplos/modelo4.py`) e ajustar os dados do dia. Gera `modelo_DDMM.json`.
3. Roteiro: copiar `exemplos/roteiro_0912.py` (dicionário G de times/cores + lista B de blocos: intro, news, lineup, goals, form, h2h, prob, corners, cards, score, cta, outro). Blocos `news` e `h2h` aceitam `title` próprio.
4. Voz: copiar `exemplos/synth_0912.py` apontando para o novo roteiro (usa deepcopy dos dados; Kokoro pm_alex, speed 1.07, pitch 1.03, Ever→Éver, like→laique). Gera `plan.json` e `tl.js`.
5. Prévia: `python3 preview.py 15 42 ...` (quadros em `prev/`). Conferir antes do render.
6. Render: 4 processos `python3 render.py <índices i%4==k>`; concat `parts/sNN.mp4` (só 0..N-1); `python3 audio.py`; mux com loudnorm -14 LUFS. Vídeo principal ≤ 95 MB (senão crf 21).
7. Shorts: `exemplos/roteiro_s_pal.py` + `short_template.html` (trocar `tl_s_pal.js` pelo nome do short); `render_short.py short_x.html sparts_x 0 1 2 3`; `audio_short.py plan_s_x.json audio_s_x.wav`.
8. Thumb: `thumb_template.html` (editar window.THUMB) + `python3 shot.py <html> <png>`.

## Publicação (só com autorização do Dr. Everton)
- YouTube principal: Windsor `upload_video` (conta 143972) a partir do link raw do branch `videos`. Plano trial: 1 upload/dia (reset 05:00 Belém).
- Shorts YouTube: comprimir (crf 27, < 3,8 MB), enviar pelo YouTube Studio no Chrome, depois Windsor `update_video_details` com título, descrição e `publish_at`.
- Thumb: YouTube Studio > Miniatura (file_upload) > Salvar.
- TikTok: TikTok Studio no Chrome, Programar data/hora, Agendar.
- Instagram: Windsor `create_video_post`, SOMENTE conta 17841465478687135 (evernaarea), nunca esp.criminalista. Não agenda: usar tarefas na hora.

## Regras do canal
Sem escudos/logos/rosto real de jogador. Aviso de zebra obrigatório. Nunca "palpite", "aposta" ou "green" nos títulos. Nenhum efeito sonoro por cima da voz.

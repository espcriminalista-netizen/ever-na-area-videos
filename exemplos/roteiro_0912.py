import json
M = json.load(open("modelo_0912.json"))
CL = "CHAMPIONS · "
G = {
 "PAL-TOL": dict(h="PALMEIRAS", a="TOLUCA", hs="PAL", as_="TOL", hc="#006437", ac="#D6001C", comp="INTERCONTINENTAL · DOHA · 09/12"),
 "BET-COM": dict(h="REAL BETIS", a="COMO", hs="BET", as_="COM", hc="#00954C", ac="#1E3A8A", comp=CL+"LA CARTUJA · 09/12"),
 "ARS-RMA": dict(h="ARSENAL", a="REAL MADRID", hs="ARS", as_="RMA", hc="#EF0107", ac="#FFFFFF", comp=CL+"EMIRATES · 09/12"),
 "BVB-INT": dict(h="DORTMUND", a="INTER", hs="BVB", as_="INT", hc="#FDE100", ac="#0068A8", comp=CL+"SIGNAL IDUNA · 09/12"),
 "LIV-POR": dict(h="LIVERPOOL", a="PORTO", hs="LIV", as_="POR", hc="#C8102E", ac="#003F87", comp=CL+"ANFIELD · 09/12"),
 "PSV-ATM": dict(h="PSV", a="ATLÉTICO", hs="PSV", as_="ATM", hc="#ED1C24", ac="#272E61", comp=CL+"PHILIPS STADION · 09/12"),
}
def NOREF(ref="Ainda não divulgado", refavg="A UEFA ainda não anunciou o árbitro"):
    return dict(nodata=True, ref=ref, refavg=refavg, note="Sem linha de cartões neste jogo")
CARD_L = "Cartões: eu não achei média confiável de cartões desta Champions. Então aqui o Ever não chuta linha!"
def P(gid, tend):
    d = dict(M[gid]["goals"]); d["tend"] = tend; return d
def C(gid): return dict(M[gid]["corners"])

B = []
B.append((None, "intro", {}, ["Chegou quem entende! Ever na Área, analisando os jogos de quarta-feira, nove de dezembro: o Palmeiras no Intercontinental e cinco jogos da Champions.",
   "Antes de eu abrir o caderno: like no vídeo e inscrição no canal, que é de graça e me deixa ainda mais convencido!"]))

# 1 PALMEIRAS x TOLUCA
B += [
 ("PAL-TOL", "news", dict(title="O QUE CADA UM PRECISA", icon="need",
   h=["Vencer pra ir à semi (Mamelodi, sábado)", "Superar o cansaço (final no domingo)", "Sonhar com o PSG (final em 16/12)"],
   a=["Salvar o semestre (caiu no México)", "Despedida (do técnico Turco Mohamed)", "Titulares (descansados em Doha)"]),
  ["Começando pelo jogo do Brasil: Palmeiras contra Toluca, o Dérbi das Américas, às catorze horas, em Doha.",
   "O Palmeiras precisa vencer pra pegar o Mamelodi Sundowns no sábado e sonhar com a final contra o PSG. Se empatar, tem prorrogação. E o problema é o cansaço: ganhou a Copa do Brasil no domingo e viajou pro Catar.",
   "O Toluca caiu na semifinal do Mexicano, mandou os titulares antes pra Doha e quer salvar o semestre na despedida do técnico Turco Mohamed."]),
 ("PAL-TOL", "news", dict(h=["Paulinho (lesão)", "Jefté (suspensão preventiva)", "Piquerez (dúvida)"], a=["Sem desfalques relatados"]),
  ["Desfalques: o Palmeiras não tem Paulinho nem Jefté, e o Piquerez ainda é dúvida.",
   "O Toluca vem com força total: Paulinho, o português, Helinho, Alexis Vega e o Luan, ex-Palmeiras."]),
 ("PAL-TOL", "lineup", {'hf': '3-4-3', 'h': [['Carlos Miguel'], ['Murilo', 'G. Gómez', 'Barboza'], ['Giay', 'Marlon Freitas', 'Evangelista', 'Arthur'], ['Arias', 'Flaco López', 'Sosa']],
   'af': '4-2-3-1', 'a': [['L. García'], ['Simón', 'B. Méndez', 'Luan', 'Gallardo'], ['F. Romero', 'N. Castro'], ['Helinho', 'J. Angulo', 'A. Vega'], ['Paulinho']], 'src': 'Itatiaia · oGol · DPF · 07/12'},
  ["Provável escalação: o Palmeiras repete a fórmula da Libertadores, com três zagueiros, e o Arthur na lateral se o Piquerez não der.",
   "O Toluca deve vir no quatro, dois, três, um, com Helinho, Vega e Paulinho na frente.",
   "Escalação provável, hein! A oficial só sai cerca de uma hora antes do jogo."]),
 ("PAL-TOL", "h2h", dict(title="TIME PARECIDO: FLAMENGO", res=["FLA 0x3 PAL · mai/26", "PAL 1x1 FLA · nov/26"], sum="Estilo igual ao do Toluca"),
  ["Agora a pergunta do chefe: quem o Palmeiras já enfrentou que joga parecido com o Toluca? Resposta do caderno: o Flamengo.",
   "O Toluca teve a maior posse do Mexicano, cinquenta e nove por cento, pressiona lá em cima e ataca com cinco ou seis jogadores. É o mesmo roteiro do Flamengo.",
   "E contra esse estilo o Palmeiras foi bem: três a zero no Maracanã, em maio, com o Flamengo com um a menos desde cedo, e um a um em novembro.",
   "O ponto fraco é o mesmo: quem ataca com tanta gente deixa espaço nas costas. E contra-ataque é a especialidade do Abel."]),
 ("PAL-TOL", "goals", dict(hf=1.68, ha=0.79, af=2.06, aa=1.35),
  ["Gols por jogo: no Brasileirão, o Palmeiras marcou um vírgula sete e sofreu só zero vírgula oito.",
   "No Mexicano, o Toluca marcou dois vírgula um e sofreu um vírgula quatro. Ataca muito, mas toma gol."]),
 ("PAL-TOL", "form", dict(h="VEVDE", a="DVEVD", hn="Campeão da Libertadores e da Copa do Brasil", an="Perdeu a última com time reserva"),
  ["Últimos cinco: o Palmeiras ganhou a Libertadores e a Copa do Brasil, mas tropeçou no Brasileirão.",
   "O Toluca venceu dois, empatou um e perdeu dois. A última derrota foi com time reserva."]),
 ("PAL-TOL", "h2h", dict(res=["PAL 1x0 TOL · jan/1959"], sum="Único jogo: vitória do Palmeiras"),
  ["Confronto direto? Só um, em mil novecentos e cinquenta e nove: Palmeiras um a zero, no México."]),
 ("PAL-TOL", "prob", P("PAL-TOL", "UNDER 2,5 GOLS (LEVE)"), ["Poisson, em campo neutro: Palmeiras quarenta e oito por cento, empate vinte e seis, Toluca vinte e seis.",
   "Mais de dois gols e meio: quarenta e seis por cento. Ambos marcam: cinquenta.",
   "Tendência leve de under, porque a defesa do Palmeiras é a segunda melhor do Brasil."]),
 ("PAL-TOL", "corners", dict(nodata=True, hv="?", hl="sem dado confiável", al="sem dado confiável", note="Sem média confiável de escanteios"),
  ["Escanteios: não achei média confiável de escanteios dos dois times nesta temporada. Então o Ever não chuta linha!"]),
 ("PAL-TOL", "cards", dict(M["PAL-TOL"]["cards"], ref="Ainda não divulgado", refavg="Média só dos times: PAL 2,0 · TOL 1,7", more="Palmeiras"),
  ["Cartões: a FIFA ainda não anunciou o árbitro. Pela média dos times, o Palmeiras leva dois amarelos por jogo no Brasileirão e o Toluca um vírgula sete.",
   "Expectativa de três vírgula sete cartões. Mais de três e meio em cinquenta e um por cento. E o Palmeiras deve levar mais.",
   "Lembrando: escanteio e cartão variam mais que gol!"]),
 ("PAL-TOL", "score", dict(sh=2, sa=1), ["Placar do Ever: Palmeiras dois, Toluca um! O Toluca vai pra cima e o Verdão mata no contra-ataque!"]),
]
B.append((None, "cta", dict(kind="LIKE"), ["Se tá gostando, deixa o like que agora é Champions League!"]))

# 2 BETIS x COMO
B += [
 ("BET-COM", "news", dict(h=["Lo Celso (lesão no joelho)"], a=["Moise Kean (lesão)", "Luis Milla (lesão)"]),
  ["Champions: Real Betis contra Como, em Sevilha, às catorze e quarenta e cinco. Os dois têm doze pontos.",
   "O Betis não tem Lo Celso. O Como perde o Moise Kean e o Luis Milla."]),
 ("BET-COM", "lineup", {'hf': '4-2-3-1', 'h': [['Valles'], ['Ortiz', 'D. Llorente', 'Natan', 'F. García'], ['Fornals', 'Roca'], ['Antony', 'Isco', 'Abde'], ['Parrott']],
   'af': '4-2-3-1', 'a': [['Butez'], ['Yan Couto', 'Ramón', 'Kempf', 'Valle'], ['Da Cunha', 'Perrone'], ['Diao', 'Nico Paz', 'Baturina'], ['Douvikas']], 'src': 'UEFA.com · 07/12'},
  ["Provável escalação: o Betis com Antony, Isco e Abde atrás do Parrott.",
   "O Como com Nico Paz armando pro Douvikas, que já tem seis gols nesta Champions.",
   "A oficial só sai cerca de uma hora antes do jogo."]),
 ("BET-COM", "goals", dict(hf=2.0, ha=1.2, af=4.0, aa=1.2),
  ["Nesta Champions, o Betis marca dois gols por jogo. O Como marca quatro! Mas esse número tem um nove a um em cima do Lens."]),
 ("BET-COM", "form", dict(h="VVDVE", a="DDVVV", hn="Venceu o Atlético por 6 a 5!", an="Duas derrotas seguidas"),
  ["O Betis vem de uma vitória maluca: seis a cinco no Atlético de Madrid!",
   "O Como perdeu os dois últimos, pro Monza e pra Cremonese."]),
 ("BET-COM", "h2h", dict(res=[], note="Primeiro jogo oficial entre os dois", sum=""),
  ["É o primeiro jogo oficial entre os dois."]),
 ("BET-COM", "prob", P("BET-COM", "OVER 2,5 GOLS"), ["Poisson: Betis trinta e dois por cento, empate vinte e um, Como quarenta e sete.",
   "Mais de dois gols e meio: setenta e um por cento. Ambos marcam: setenta. Tendência de over!"]),
 ("BET-COM", "corners", C("BET-COM"), ["Escanteios: os jogos do Como nesta Champions tiveram menos de seis escanteios em média. Expectativa de sete e meio: tendência de under de escanteios."]),
 ("BET-COM", "cards", NOREF(), [CARD_L]),
 ("BET-COM", "score", dict(sh=2, sa=2), ["Placar do Ever: Betis dois, Como dois! Pelo Poisson, dá empate!"]),
]

# 3 ARSENAL x REAL MADRID
B += [
 ("ARS-RMA", "news", dict(h=["Saka (lesão)", "Zubimendi (lesão)"], a=["Rodrygo (lesão)", "Raúl Asencio (lesão)", "Konaté (dúvida)", "Mbappé (dúvida)"]),
  ["Agora o jogão: Arsenal contra Real Madrid, no Emirates, às dezessete horas.",
   "O Arsenal não tem Saka nem Zubimendi.",
   "O Real não tem Rodrygo nem Asencio. Konaté e Mbappé são dúvida."]),
 ("ARS-RMA", "lineup", {'hf': '4-2-3-1', 'h': [['Raya'], ['Timber', 'Konsa', 'Gabriel', 'Calafiori'], ['Lewis-Skelly', 'Rice'], ['Madueke', 'Ødegaard', 'Eze'], ['Havertz']],
   'af': '4-2-3-1', 'a': [['Courtois'], ['Valverde', 'Rüdiger', 'Huijsen', 'Cucurella'], ['Tchouaméni', 'Camavinga'], ['Arda Güler', 'Bellingham', 'Vini Jr.'], ['Mbappé']], 'src': 'UEFA.com · 07/12'},
  ["Provável escalação: o Arsenal com Madueke no lugar do Saka e Havertz na frente.",
   "O Real com Bellingham, Vini Júnior e Mbappé, se ele tiver condição.",
   "A oficial só sai cerca de uma hora antes do jogo."]),
 ("ARS-RMA", "goals", dict(hf=1.8, ha=0.8, af=3.6, aa=1.6),
  ["O Arsenal tem a melhor defesa da Champions: zero vírgula oito gol sofrido por jogo. O Real marca três vírgula seis, mas ainda não fez nenhum jogo sem sofrer gol."]),
 ("ARS-RMA", "form", dict(h="EEEEE", a="EVDVV", hn="5 empates seguidos", an="5 vitórias em 5 na Champions"),
  ["Olha que curioso: o Arsenal empatou os últimos cinco jogos!",
   "O Real é o único cem por cento da Champions: cinco vitórias em cinco."]),
 ("ARS-RMA", "h2h", dict(res=["RMA 1x2 ARS · abr/25", "ARS 3x0 RMA · abr/25", "ARS 0x0 RMA · mar/06", "RMA 0x1 ARS · fev/06"], sum="O Real nunca venceu o Arsenal"),
  ["E o tabu: o Real Madrid nunca venceu o Arsenal. Em quatro jogos, foram três vitórias do Arsenal e um empate."]),
 ("ARS-RMA", "prob", P("ARS-RMA", "OVER 2,5 GOLS"), ["Poisson: Arsenal quarenta e dois por cento, empate vinte e três, Real trinta e seis.",
   "Mais de dois gols e meio: sessenta e seis por cento. Tendência de over!"]),
 ("ARS-RMA", "corners", C("ARS-RMA"), ["Escanteios: expectativa de nove no total. Mais de oito e meio em cinquenta e seis por cento."]),
 ("ARS-RMA", "cards", NOREF(), [CARD_L]),
 ("ARS-RMA", "score", dict(sh=2, sa=1), ["Placar do Ever: Arsenal dois, Real Madrid um! O tabu continua!"]),
]
B.append((None, "cta", dict(kind="COMENTA"), ["Comenta aí: o Real quebra o tabu ou o caderno do Ever acerta de novo?"]))

# 4 DORTMUND x INTER
B += [
 ("BVB-INT", "news", dict(h=["Inácio (lesão)", "Kaba (lesão)", "Reggiani (lesão)", "Anton e Ryerson (doentes)"], a=["Bastoni (lesão)", "Çalhanoğlu (lesão)", "Bisseck (dúvida)"]),
  ["Quarto jogo: Borussia Dortmund contra Inter de Milão, às dezessete horas.",
   "O Dortmund tem três machucados, e o Anton e o Ryerson estão doentes.",
   "A Inter perde Bastoni e Çalhanoğlu."]),
 ("BVB-INT", "lineup", {'hf': '3-4-2-1', 'h': [['Kobel'], ['Gadou', 'Anton', 'Schlotterbeck'], ['Ryerson', 'Veerman', 'Nmecha', 'Svensson'], ['Bellingham', 'Sabitzer'], ['Guirassy']],
   'af': '3-1-4-2', 'a': [['J. Martínez'], ['Bisseck', 'Akanji', 'C. Augusto'], ['Sučić'], ['Spence', 'Barella', 'Zieliński', 'Dimarco'], ['Lautaro', 'Esposito']], 'src': 'UEFA.com · 07/12'},
  ["Provável escalação: o Dortmund com três zagueiros e Guirassy na frente.",
   "A Inter também com três atrás, e Lautaro com Esposito no ataque.",
   "A oficial só sai cerca de uma hora antes do jogo."]),
 ("BVB-INT", "goals", dict(hf=1.6, ha=1.2, af=2.0, aa=1.2),
  ["Nesta Champions, o Dortmund marca um vírgula seis e sofre um vírgula dois. A Inter marca dois e sofre um vírgula dois."]),
 ("BVB-INT", "form", dict(h="VDDEV", a="EVVVE", hn="Líder da Bundesliga", an="Invicta nos últimos 5"),
  ["O Dortmund é líder da Bundesliga, mas perdeu dois dos últimos cinco.",
   "A Inter está invicta, mas empatou quatro a quatro com o Frosinone no sábado."]),
 ("BVB-INT", "h2h", dict(res=["jan/26 · Inter venceu em Dortmund"], sum="7 jogos: Inter 4, BVB 2, 1 empate"),
  ["No confronto direto, a Inter venceu quatro de sete. E a última vitória foi justamente em Dortmund, em janeiro."]),
 ("BVB-INT", "prob", P("BVB-INT", "OVER 2,5 GOLS (LEVE)"), ["Poisson: Dortmund quarenta e um por cento, empate vinte e cinco, Inter trinta e quatro.",
   "Mais de dois gols e meio: cinquenta e quatro por cento. Over, mas leve."]),
 ("BVB-INT", "corners", C("BVB-INT"), ["Escanteios: os jogos dos dois nesta Champions passaram de onze escanteios em média. Expectativa de onze, e mais de nove e meio em sessenta e sete por cento."]),
 ("BVB-INT", "cards", NOREF("Michael Oliver", "Sem média dele nesta Champions"), ["Cartões: o árbitro deve ser o inglês Michael Oliver, mas eu não achei média confiável dos times. Sem linha de cartões aqui."]),
 ("BVB-INT", "score", dict(sh=1, sa=1), ["Placar do Ever: Dortmund um, Inter um! E olha a ousadia: a Inter não empata na Champions há dezessete jogos. Mas pelo Poisson, dá empate!"]),
]

# 5 LIVERPOOL x PORTO
B += [
 ("LIV-POR", "news", dict(h=["Ekitiké (lesão)", "Gravenberch (lesão)", "Bradley (lesão)", "Gakpo (dúvida)"], a=["Sem desfalques relatados"]),
  ["Quinto jogo: Liverpool contra Porto, em Anfield, às dezessete horas.",
   "O Liverpool tem quatro machucados, entre eles Ekitiké e Gravenberch, e o Gakpo é dúvida. O Porto vem completo."]),
 ("LIV-POR", "lineup", {'hf': '4-2-3-1', 'h': [['Alisson'], ['Araújo', 'Jacquet', 'Van Dijk', 'Kerkez'], ['Mac Allister', 'Szoboszlai'], ['Muñoz', 'Wirtz', 'Ngumoha'], ['Isak']],
   'af': '4-3-3', 'a': [['Diogo Costa'], ['A. Costa', 'Kiwior', 'Bednarek', 'Sanusi'], ['Froholdt', 'Rosario', 'G. Veiga'], ['Pepê', 'André Silva', 'Sainz']], 'src': 'UEFA.com · 07/12'},
  ["Provável escalação: o Liverpool com Wirtz armando pro Isak.",
   "O Porto no quatro, três, três, com Gabri Veiga e Pepê.",
   "A oficial só sai cerca de uma hora antes do jogo."]),
 ("LIV-POR", "goals", dict(hf=3.4, ha=2.0, af=1.4, aa=1.4),
  ["Nesta Champions, o Liverpool marca três vírgula quatro gols por jogo, mas sofre dois. O Porto marca e sofre um vírgula quatro."]),
 ("LIV-POR", "form", dict(h="DVEVV", a="VVDDD", hn="Levou 3 do Chelsea no sábado", an="Só Champions: 2 vitórias seguidas"),
  ["O Liverpool levou três a zero do Chelsea no sábado.",
   "O Porto começou a Champions com três derrotas, mas venceu as duas últimas."]),
 ("LIV-POR", "h2h", dict(res=["LIV 2x0 POR · nov/21", "POR 1x5 LIV · set/21", "POR 1x4 LIV · abr/19", "LIV 2x0 POR · abr/19", "LIV 0x0 POR · mar/18"], sum="Porto nunca venceu o Liverpool"),
  ["Mais um tabu: em dez jogos, o Porto nunca venceu o Liverpool. Foram sete vitórias inglesas e três empates."]),
 ("LIV-POR", "prob", P("LIV-POR", "OVER 2,5 GOLS"), ["Poisson: Liverpool sessenta e um por cento, empate dezoito, Porto vinte e um.",
   "Mais de dois gols e meio: setenta e seis por cento. Tendência de over!"]),
 ("LIV-POR", "corners", C("LIV-POR"), ["Escanteios: os jogos do Liverpool nesta Champions tiveram doze e meio escanteios em média. Expectativa de dez no jogo."]),
 ("LIV-POR", "cards", NOREF(), [CARD_L]),
 ("LIV-POR", "score", dict(sh=2, sa=1), ["Placar do Ever: Liverpool dois, Porto um!"]),
]
B.append((None, "cta", dict(kind="INSCREVA"), ["Ainda não é inscrito? Corre lá, que falta só um jogo!"]))

# 6 PSV x ATLÉTICO
B += [
 ("PSV-ATM", "news", dict(h=["Mijnans (lesão)", "Mauro Júnior (lesão)", "Ouaissa (lesão)"], a=["Lookman (lesão)", "Sørloth (lesão)"]),
  ["E o último: PSV contra Atlético de Madrid, na Holanda, às dezessete horas.",
   "O PSV perde o Mijnans, que tem dez gols na temporada. O Atlético não tem Lookman nem Sørloth."]),
 ("PSV-ATM", "lineup", {'hf': '4-3-3', 'h': [['Kovář'], ['Dest', 'Geertruida', 'Obispo', 'Kostić'], ['Sano', 'Til', 'Wanner'], ['Perišić', 'Pepi', 'Van Bommel']],
   'af': '4-5-1', 'a': [['Oblak'], ['Llorente', 'Romero', 'Hancko', 'Grimaldo'], ['Simeone', 'Barrios', 'Koke', 'Cardoso', 'Baena'], ['Julián Álvarez']], 'src': 'UEFA.com · 07/12'},
  ["Provável escalação: o PSV no quatro, três, três, com Perišić e Pepi.",
   "O Atlético com cinco no meio e Julián Álvarez sozinho na frente.",
   "A oficial só sai cerca de uma hora antes do jogo."]),
 ("PSV-ATM", "goals", dict(hf=0.8, ha=1.8, af=1.2, aa=1.0),
  ["Nesta Champions, o PSV marca só zero vírgula oito por jogo e sofre um vírgula oito. O Atlético marca um vírgula dois e sofre um."]),
 ("PSV-ATM", "form", dict(h="VVDVV", a="DDVVV", hn="Líder da Eredivisie", an="Levou 6 do Betis no fim de semana"),
  ["O PSV lidera a liga holandesa e ganhou os dois últimos.",
   "O Atlético perdeu os dois últimos, incluindo aquele seis a cinco pro Betis."]),
 ("PSV-ATM", "h2h", dict(res=["PSV 2x3 ATM · dez/25", "ATM 0x0 PSV · mar/16", "PSV 0x0 ATM · fev/16"], sum="PSV nunca venceu o Atlético"),
  ["E o terceiro tabu do dia: o PSV nunca venceu o Atlético. Em sete jogos, cinco vitórias do Atlético e dois empates."]),
 ("PSV-ATM", "prob", P("PSV-ATM", "UNDER 2,5 GOLS"), ["Poisson: PSV vinte e sete por cento, empate trinta, Atlético quarenta e três.",
   "Mais de dois gols e meio: só trinta e quatro por cento. Esse é o jogo de under do dia!"]),
 ("PSV-ATM", "corners", C("PSV-ATM"), ["Escanteios: expectativa de nove e meio. Mais de oito e meio em sessenta por cento."]),
 ("PSV-ATM", "cards", NOREF(), [CARD_L]),
 ("PSV-ATM", "score", dict(sh=0, sa=1), ["Placar do Ever: PSV zero, Atlético um! O tabu segue!"]),
]
B.append((None, "cta", dict(kind="FINAL"), ["E aí, qual vai ser o jogo mais disputado: Arsenal e Real ou Palmeiras e Toluca? Comenta aí embaixo!", "Se inscreve, ativa o sininho e segue o Ever na Área!"]))
B.append((None, "outro", {}, ["Agora, presta atenção!",
   "Este vídeo é um conteúdo informativo para quem ama futebol. Aqui a gente analisa matematicamente as estatísticas e as probabilidades, e de forma alguma incentivamos você a apostar.",
   "Isso aqui não é palpite: nenhuma previsão ou percentual garante resultado. Mesmo que a estatística aponte cem por cento, pode dar zebra, que é quando o resultado final vai contra tudo o que a análise apontou.",
   "Fui! O caderno do Ever não mente!"]))
DATE = "QUARTA · 09/12/2026"

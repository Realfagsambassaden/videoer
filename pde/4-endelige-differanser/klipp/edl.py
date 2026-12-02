# Klippeliste for «Endelige differanser» fra Video4_endeligediff_opptak1.mov (kildetider i s, 25 fps).
# § = nytt steg i manus: kunstpause (0.6 s frosset første bilde). Type: 'K' kald start, '1'–'3' delene, 'X' nøyaktige grenser (slaget).
B=[
(57.0,74.45,'K','datamaskinen kan bare + − × ÷ – hvordan løser den diff.ligninger?'),
(89.4,102.3,'1','§vi kan lære den regler'),
(102.8,117.1,'1','SymPy'),
(146.0,160.8,'1','§noen ganger upraktisk/umulig å løse eksakt, uansett regelbok'),
(161.4,168.4,'1','annen metode: numerikk'),
(333.9,352.3,'1','§numerikk: gi avkall på eksakte svar, kontroll på feilen'),
(352.5,364.3,'1','sårbart: dele på bittesmå størrelser'),
(375.9,383.8,'1','hvordan i en datamaskin? la oss se'),
(607.2,614.2,'2','§punkt 1: vær litt diskré – diskretiser'),
(614.6,630.3,'2','rutenett med avstand h'),
(640.5,648.3,'2','U_i'),
(656.1,664.7,'2','U_{i−1} og U_{i+1}'),
(683.7,695.1,'3','§punkt 2: dropp h → 0'),
(701.2,711.9,'3','h fryktelig liten, ikke infinitesimal'),
(721.7,731.3,'3','sekanten gjennom to nære punkter'),
(762.5,767.9,'3','ikke helt riktig, men feilen blir liten'),
(778.2,790.9,'3','§framover- og bakoverdifferanse'),
(815.4,820.72,'3','§enda bedre: sekanten gjennom naboene («… deriverte i»)'),
(567.76,569.40,'X','«punktet x i» fra tidligere (læreren sa bare «x»)'),
(822.72,831.7,'3','det får vi ved sekanten gjennom naboene'),
(836.1,841.3,'3','sentraldifferanse – formelen'),
(929.5,997.2,'3','§test: x² i x = 1, 2.1 / 1.9 / 2.0'),
(997.2,999.36,'X','reaksjonen med armene (hele)'),
(999.36,1005.1,'3','spesialtilfelle for andregradspolynomer'),
(1073.5,1089.0,'3','feilene like store, motsatt fortegn – veier hverandre opp'),
(1188.5,1208.0,'3','§bedre jo mindre h: ÷10 og ÷100'),
(1226.8,1228.6,'X','SLAG mot kameraet (speedes opp)'),
(1230.7,1239.0,'3','§den andrederiverte: stigning høyre − venstre, delt på h'),
(1255.2,1261.4,'3','formelen'),
(1305.12,1312.8,'3','denne andrederiverte, denne formelen: avvik fra gjennomsnittet av naboene'),
(1329.7,1336.3,'3','§oppsummert: diskretisert og tilnærmet'),
(1355.0,1360.5,'X','… og løse differensialligninger numerisk (+0.5 s)'),
]
# lengre pause (bilder à 0.04 s) foran enkelte steg: 929.52 = sentralformelen holdes alene, så «boing» (læreren skjult)
PAUSE={929.52:75}
# overgang i hver 1 s-pause (nøkkel = kildestart for steget): varieres mellom knurv, sveip og svamp (overgang.py)
OVERGANG={146.0:'knurv',333.92:'sveip',607.52:'svamp',683.68:'knurv',778.2:'svamp',816.16:'sveip',1188.56:'knurv',1329.68:'sveip'}

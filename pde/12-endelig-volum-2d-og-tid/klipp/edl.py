# Klippeliste for «Endelig volum i 2D og i tid» fra «12_takeA.mov» + «12_takeB.mov» (proxy i skyen, satt etter hverandre: B-tider = 1107.04 + t).
# Kildetider i s, 25 fps. § = nytt steg. 'K' kald start.
B=[
(23.04,35.4,'K','endelig volum på ei plate i 2D, så med tid – hva skjer når vi går litt for fort?'),
(47.8,55.88,'1','§utvidelsen fra én til to dimensjoner er at hver node får fire naboer (tatt med igjen 15. desember 2026 – uten den hang «det er vest og øst» i lufta)'),
(56.56,60.3,'1','det er vest og øst, nord og sør'),
(65.8,70.2,'1','ligningen blir den samme, bare med to naboer til'),
(140.7,145.5,'1','langs veggene klipper vi koblingene som i 1D'),
(176.1,189.7,'1','ny type randcelle: hjørnene – bidrag fra to vegger'),
(341.0,366.9,'1','plate 3×4: kjent varmefluks inn fra vest → S^u; øst og sør isolert, nord 100 grader'),
(380.3,386.96,'1','varmest der varmen kommer inn: 260 grader (slutter før «og kaldest», som ellers sies to ganger – læreren 15. desember 2026)'),
(396.2,400.96,'1','kaldest ved den kalde nordveggen, den som holdes ved 100 grader (slutter før «eller den som vil være 100 grader»)'),
(444.0,452.6,'1','sjekken: fire celler tar inn 500 W hver, totalt 2000 W'),
(542.5,547.8,'1','nordveggen: også der går det 2000 W ut'),
(552.7,557.9,'1','energien er bevart – en fin konsistenssjekk'),
(696.6,705.6,'2','§nå går klokka – temperaturen i cellen endrer seg'),
(750.9,756.9,'2','endringen: varmekapasitet · temperaturendring / tidsintervall'),
(781.4,788.4,'2','det enkleste: fluksene fra temperaturene som er nå'),
(818.3,823.0,'2','da regner vi ut den nye temperaturen direkte, celle for celle'),
(826.2,828.6,'2','et eksplisitt skjema'),
(836.3,845.3,'2','ordner vi ligningene: den nye temperaturen er et vektet gjennomsnitt'),
(851.6,855.9,'2','litt fra den gamle temperaturen i cellen, litt fra naboene'),
(866.4,870.4,'2','vektene summerer seg til én'),
(871.3,877.25,'2','så lenge hver vekt er positiv: ingen nye topper'),
(886.9,889.3,'2','varmen bare jevner seg ut'),
(918.6,925.9,'3','§vekten på cellen selv er det som blir igjen av én'),
(939.8,943.3,'3','naboenes vekter vokser med tidssteget'),
(948.7,951.6,'3','blir tidssteget for stort'),
(960.2,964.8,'3','blir til slutt cellens egen vekt negativ'),
(981.3,985.12,'3','varm nå → for kald neste gang'),
(989.6,993.96,'3','så for varm igjen – ustabilt, sagtenner'),
(1045.7,1053.2,'3','randcellen er koblet med 2a: totalt 3a'),
(1079.6,1085.2,'3','det som er koblet sterkest tåler dårligst store tidssteg'),
(1131.0,1138.6,'4','§vil du slippe grensen: et implisitt skjema'),
(1146.7,1156.6,'4','fluksene med de nye temperaturene → et ligningssystem'),
(1176.7,1181.9,'4','en ligning i hvert punkt – et ligningssystem for hvert tidssteg'),
(1208.96,1219.8,'4','igjen et vektet gjennomsnitt – men av de nye nabotemperaturene'),
(1229.0,1233.3,'4','ingenting trekkes fra: alle vektene positive'),
(1244.9,1254.1,'4','stabilt uansett tidssteg; nøyaktig bare med små steg'),
(1293.0,1303.5,'5','§i 2D flere naboer; i tid eksplisitt eller implisitt'),
]
PAUSE={}
START={}
# Slutter som flyttes så halen av siste ord kommer med (læreren 15. desember 2026: ikke klipp lyden noe sted). Nøkkel = sluttid i biter_plan.json.
SLUTT={547.8:548.08,840.52:840.84,889.28:889.48,1156.6:1156.8,1214.4:1214.6,1248.16:1248.36,351.76:351.84,990.96:991.04}
OVERGANG={47.8:'svamp',696.6:'knurv',918.6:'sveip',1131.0:'svamp',1293.0:'knurv'}

# Klippeliste for «Randverdiproblem» fra «Manus 5 Ben.mov» (kildetider i s, 25 fps).
# § = nytt steg i manus: 1 s pause med overgang (overgang.py). Type: 'K' kald start, '1'–'3' delene, 'X' nøyaktige grenser.
# X med «FART=k» i teksten speedes opp k ganger med stille lyd.
B=[
(743.9,748.6,'K','… som vi selvfølgelig lett tar i hodet – gi meg et lite sekund nå'),
(18.2,30.2,'1','med endelige differanser … løse differensialligninger'),
(48.3,80.3,'1','§randverdiproblem med Dirichlet-betingelser: intervall, kjenner funksjonen på randen'),
(368.5,386.0,'1','strømledning mellom to stolper, avstand 1, u(0) = u(1) = 0'),
(206.4,219.0,'1','krumningen er konstant: u_xx = 2'),
(225.9,230.7,'1','her er randverdiproblemet'),
(269.8,280.5,'1','eksakt løsning: integrere to ganger'),
(280.8,295.0,'1','lille u (eksakt) og store U (numerisk)'),
(315.8,323.4,'1','oppskriften har fire steg'),
(397.8,417.0,'2','§steg 1: diskretiser – fem deler, fire indre punkter, to randpunkter'),
(417.1,421.16,'2','h = 0.2'),
(428.7,431.6,'2','hvis vi har konstant steglengde h'),
(479.9,492.2,'2','§steg 2: bytt u_xx med differansen'),
(493.9,495.6,'2','§steg 3'),
(515.5,529.5,'2','bytt lille u med store U'),
(622.0,634.2,'2','§lo and behold – fire helt vanlige ligninger, én per indre punkt'),
(634.5,638.7,'2','U₀ dukker opp i den første'),
(643.0,651.8,'2','randverdien er kjent'),
(703.3,722.1,'2','§hver ligning har ett punkt og to naboer – A·U = b'),
(727.4,729.4,'2','matrisen A'),
(729.9,748.6,'2','tridiagonal – løser vi i hodet'),
(748.6,766.0,'X','tenker i hodet FART=4'),
(766.0,781.3,'3','§steg 4: ledningen henger ned'),
(832.3,838.7,'3','§henter inn den eksakte løsningen'),
(852.2,858.9,'3','overensstemmelsen er perfekt'),
(859.5,867.9,'3','spesialtilfelle – andregradspolynom; generelt et avvik'),
(940.2,950.6,'3','§fire steg → ligningssystem, løst på et blunk'),
]
PAUSE={}
OVERGANG={48.4:'sveip',397.8:'knurv',479.92:'svamp',493.92:'sveip',622.0:'knurv',703.36:'svamp',766.0:'sveip',832.32:'knurv',940.2:'svamp'}

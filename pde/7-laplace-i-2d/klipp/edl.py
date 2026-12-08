# Klippeliste for «Laplace i 2D» fra «Manus 7.mov» og «Manus 7 slutt.mov» (kildetider i s, 25 fps).
# Tider ≥ 2000 er i «Manus 7 slutt.mov» (t − 2000). § = nytt steg med overgang. 'K' kald start.
B=[
(66.6,79.4,'K','temperaturen midt på en plate – 100 °C på én kant, 0 på de tre andre? Overraskende enkelt'),
(85.5,108.9,'1','§en ekte PDE: x- og y-retning; Laplace: u_xx + u_yy = 0'),
(210.1,231.9,'1','§oppskriften som før: rutenett med avstand h, bytt u_xx og u_yy med differanser'),
(238.6,255.6,'1','legger sammen: fempunktsformelen – fire naboer'),
(413.3,427.4,'2','§da sier fempunktsformelen noe vakkert: U_ij = en fjerdedel av summen av naboene («Ja,» kuttes bort i lag_biter via START)'),
(431.4,446.8,'2','gjennomsnittet av naboene – ingen topper eller bunner inne i plata'),
(345.8,347.1,'2','vakkert, eller hva?'),
(497.2,507.5,'2','§i prinsippet: A·U = b'),
(557.6,578.1,'2','100 × 100 punkter: 10⁴ ukjente, 10⁸ tall, nesten alle null – krøkkete'),
(654.1,692.9,'2','§i stedet: gjett 0 overalt, oppdater med gjennomsnittet, gjenta til det konvergerer'),
(703.8,713.5,'3','§hele runden fra gamle data: Jacobi'),
(757.0,769.4,'3','etter første runde: bare raden ved den varme kanten, 25 °C'),
(776.2,793.3,'3','de neste radene forblir 0 – ny runde, ny runde'),
(810.7,815.7,'3','varmen siver bare ett punkt om gangen'),
(838.0,852.9,'3','§Gauss-Seidel: bruk de nye verdiene med en gang'),
(873.8,881.6,'3','varmen når helt ned allerede i første runde'),
(3453.1,3458.35,'3','NYTT OPPTAK: for denne type problem er Gauss–Seidel omtrent dobbelt så rask som Jacobi'),
(907.4,912.6,'3','i dette tilfellet femten mot 28'),
(918.7,926.3,'3','§midtpunktet: 25 grader'),
(946.4,952.1,'3','gjennomsnittet av de fire kantene'),
(2006.2,2014.9,'3','§i 2D: hvert punkt er gjennomsnittet av fire naboer – som en god nordmann'),
(3556.9,3584.1,'3','NYTT OPPTAK: det rene gjennomsnittet gjelder bare Laplace; kildeledd/koeffisienter gir annet uttrykk; Jacobi og Gauss–Seidel virker likt'),
(2015.08,2024.95,'3','denne løsningen fant vi ved å la punktet snakke med naboene – syforeningen – jeg blir litt forarget'),
(2026.32,2026.64,'3','romtone etter «forarget» (læreren 8. desember 2026: «forarget» ble kuttet for tidlig – neste ord «Det» starter 2024.96)'),
(1004.4,1004.56,'3','«Men» (læreren 4. desember 2026: kutt rett til «men prøv dem på noen oppgaver»)'),
(1006.28,1011.20,'3','prøv dem på noen oppgaver, unge mann, eller kvinne, eller hva de enn måtte være – hele setningen (læreren 8. desember 2026: kuttet etter «oppgave» to ganger); tale slutter 1010.44'),
]
PAUSE={}
START={413.3:413.88}   # NB: lyden i bitene fra Macen ligger 0.085 s tidligere enn i lyd16k – kuttider = lyd16k-tid + 0.085   # tvungen start (kutter et ord i begynnelsen)
OVERGANG={210.16:'sveip',413.88:'sveip',497.2:'knurv',654.16:'svamp',703.8:'knurv',838.0:'sveip',918.72:'svamp',2006.24:'knurv'}  # sveip der plata blir stående

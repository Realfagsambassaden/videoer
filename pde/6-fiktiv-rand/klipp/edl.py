# Klippeliste for «Fiktiv rand» fra «Manus 6 Ben.mov» (kildetider i s, 25 fps).
# § = nytt steg: 1 s pause med overgang (overgang.py). Type: 'K' kald start, '1'–'3' delene, 'X' nøyaktige grenser (FART=k speedes opp).
B=[
(48.5,53.2,'K','hva gjør vi når vi bare kjenner den deriverte på randen?'),
(62.1,67.4,'K','da later vi som om løsningen fortsetter litt forbi randen'),
(36.1,47.2,'1','med Dirichlet-betingelser kjenner vi funksjonen på randen'),
(21.7,27.7,'1','hva skjer hvis vi ikke vet verdien på randa? (bindeledd – læreren 4. desember 2026)'),
(3111.85,3118.0,'1','§NYTT OPPTAK: som et eksempel en slakk ledning med jevn last, festet i høyre endepunkt'),
(122.6,125.44,'1','så der vet jeg at utslaget er null'),
(3173.1,3187.15,'1','NYTT OPPTAK: venstre endepunkt: lett ring som glir friksjonsfritt loddrett opp og ned → u_x(0) = 0'),
(141.5,148.3,'1','den romlige deriverte må være null – ledningen går rett ut fra ringen'),
(157.3,161.5,'1','det kalles en Neumann-betingelse'),
(320.0,344.9,'1','§U0 er også ukjent – vi trenger én ligning til, fra randbetingelsen'),
(366.5,384.8,'1','enkleste: framoverdifferanse for u_x – men unøyaktig, og det sprer seg'),
(414.0,422.75,'2','§her kommer trikset: vi later som ledningen fortsetter (første «fiktivt randpunkt» kuttet)'),
(440.2,450.1,'2','et fiktivt randpunkt, U−1. Det finnes ikke, men gir et punkt på hver side'),
(456.7,461.6,'2','da kan vi bruke sentraldifferansen også der'),
(484.9,496.4,'2','randbetingelsen: den deriverte i null er null – med sentraldifferansen'),
(513.3,523.4,'2','(U1 − U−1)/2h = 0, altså U1 = U−1'),
(3314.8,3324.85,'2','NYTT OPPTAK: her er den deriverte null, så U−1 blir et speilbilde av U1'),
(560.1,567.4,'2','§sett alt inn i uttrykket for u_xx i randpunktet'),
(572.0,574.4,'2','det fiktive punktet forsvinner igjen'),
(581.6,595.2,'2','én ny ligning med bare U0 og U1 – voilà!'),
(688.5,705.9,'2','§det beste av alt: A er fortsatt tridiagonal'),
(714.6,718.0,'2','sånn som for Dirichlet-betingelsene'),
(759.5,775.6,'3','§resultatet: parabelen, x² − 1 i hodet, perfekt'),
(775.7,781.6,'3','spesialtilfelle: andregradspolynom'),
(786.8,791.4,'3','generelt: et avvik'),
(855.8,885.3,'3','§Neumann: lukk øynene, fiktiv rand, sentraldifferanse, fjern punktet – hokus pokus'),
]
PAUSE={}
OVERGANG={3111.84:'knurv',320.0:'sveip',414.0:'sveip',560.16:'sveip',688.56:'sveip',759.6:'sveip',855.8:'svamp'}  # sveip der ledningen blir stående (ingen vasking og nytegning – læreren 3. desember 2026)

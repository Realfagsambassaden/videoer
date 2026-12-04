# Manus: Fiktiv rand – når randen gir stigningen

**Tema: Partielle differensialligninger · undertema: Endelige differanser · ca. 3 min ferdig film (ca. 285 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.3.4)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`.

Tre idéer: (1) med en Neumann-betingelse er randverdien ukjent, så vi får én ukjent til, (2) den naive framoverdifferansen ved randen ødelegger nøyaktigheten i hele løsningen, (3) fiktiv rand: et tenkt punkt utenfor randen gir sentraldifferanse også der – og matrisen er fortsatt tridiagonal.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «RVP: ligningssystem».

> Med Dirichlet-betingelser kjenner vi verdien av funksjonen på randen, og kan bruke randverdiene til å bestemme den på resten av domenet. Men hva gjør vi når vi bare kjenner den deriverte på randen? Jo, da later vi som om løsningen fortsetter litt forbi randen.

**[Du: hånda som en flat kant; ved «fortsetter litt forbi randen»: skyv hånda forbi kanten, ut i lufta, med et lurt smil.]**
*På skjermen:* Den hengende ledningen. Venstre stolpe forsvinner (puff), og en stiplet, grå forlengelse av ledningen dukker opp utenfor bildet til venstre, med et lite «?».

### 1. Neumann: én ukjent til (0:00–0:55)
*Kartet:* lyser på «RVP: ligningssystem».

> Ta en slak ledning med jevnt fordelt last, så den andrederiverte er konstant: u x x lik to. Høyre ende er festet: u av én er null. Men i venstre ende er ledningen festet i en lett ring som glir uten friksjon opp og ned langs en loddrett stang. Da vet vi ikke høyden der – bare at ledningen er vannrett: u x av null er null. Det kalles en Neumann-betingelse.

> Nå er både randpunktet U null og de indre punktene ukjente. Vi har altså én ukjent mer enn før – og trenger én ligning til, i selve randpunktet. Den må komme fra randbetingelsen.

> Det enkleste er å bruke framoverdifferansen for u x: U én minus U null, delt på h, lik null. Men den er unøyaktig – og hvis løsningen vår blir dårlig på randen så blir hele løsningen gjerne dårlig.

**[Du: venstre hånd som en ring som glir opp og ned langs en loddrett stang. Ved «unøyaktig»: rynk på nesa.]**
*På skjermen:*
1. Ledningen mellom en stolpe til høyre (oransje «u(1) = 0») og en ring på en loddrett stang til venstre (oransje «u_x(0) = 0», en liten vannrett pil ved ringen).
2. Intervallet deles i fire (h = 0.25). Nå er også randpunktet x₀ turkis og tomt: «U₀ = ?».
3. Framoverdifferansen bygges: «(U₁ − U₀)/h = 0». Løsningen tegnes (rød stiplet) oppå den eksakte parabelen (grønn): venstre ende står 0.25 for høyt. Lapp i gult: «feilen sprer seg».

### 2. Fiktiv rand (0:55–2:15)
*Kartet:* lyser på «RVP: ligningssystem».

> Trikset er å late som om ledningen fortsetter ett steg til, ut til et *fiktivt* punkt U minus én. Det finnes ikke – men det gir oss en nabo på hver side av randen.

> Da kan vi bruke sentraldifferansen også i randpunktet. Randbetingelsen sier at den deriverte, u x, er null på randen – og med sentraldifferansen blir det *dette*: U én minus U minus én, delt på to h, er null. Altså er U minus én lik U én: Det fiktive punktet er bare et speilbilde.

> Så setter vi det inn i ligningen for u x x i randpunktet – og det fiktive punktet forsvinner igjen. Vi står igjen med én ny ligning, og den inneholder bare U null og naboen U én. Matrisen er fortsatt tridiagonal!

> Og resultatet? Nøyaktig parabelen. Randen er like nøyaktig som de indre punktene. Sammenligner vi med den eksakte løsningen, x i andre minus én (sorry, la meg bare ta den kjapt i hodet her … og så plotte den … der ja!), ser vi at den blir nøyaktig lik. Det er igjen et spesialtilfelle – generelt vil det være et avvik.

**[Du: ved «fortsetter ett steg til»: før hånda ut over kanten. Ved «speilbilde»: hold hendene som to speilbilder. Ved «forsvinner igjen»: «puff» med fingrene.]**
*På skjermen:*
1. Et grått, stiplet punkt x₋₁ dukker opp til venstre for randen (pop), med «U₋₁ (fiktiv)».
2. Sentraldifferansen ved randen: «(U₁ − U₋₁)/(2h) = 0» → «U₋₁ = U₁». U₋₁ og U₁ blinker samtidig, og ledningen speiles om randen (svisj).
3. Den grønne boksen for u_xx settes inn i x₀: «(U₁ − 2U₀ + U₋₁)/h² = 2». U₋₁ byttes med U₁ (pop), og vi får «(2U₁ − 2U₀)/h² = 2». Det grå punktet forsvinner (puff).
4. Matrisen (4 × 4): første rad blir «−2 2», resten som før. Lapp: «fortsatt tridiagonal».
5. Løsningen (−1, −0.9375, −0.75, −0.4375) legger seg nøyaktig på parabelen x² − 1: «eksakt ✓» (pling). Den røde, naive løsningen tones ut ved siden av.

### 3. Avslutning (2:15–2:30)
*Kartet:* lyser på «RVP: ligningssystem».

> Så: For Neumann-betingelser, altså når du vet den deriverte på randen i stedet for selve randverdien, lukker vi øynene, slenger inn en fiktiv rand, bruker sentraldifferansen og fjerner punktet igjen. Hokus pokus – så er problemet løst! 

**[Du: pek ned mot oppgavene.]**
*På skjermen:* Det grå fiktive punktet, en speilingspil og den grønne parabelen. Fysikkhjelp-logoen.

---

**Fysikken:** En friksjonsfri ring kan bare dytte vinkelrett på stanga. På en *loddrett* stang er kraften vannrett, så ledningen må gå vannrett ut fra ringen: u_x(0) = 0. (På en vannrett stang ville ledningen gått loddrett ut – feil i første versjon av manus.) Ringen er lett (uten masse), så tyngden på ledningen drar den ned til ledningen ligger vannrett der; høyden u(0) er ukjent (blir −1 med u = x² − 1).

**Tall (regnet i Python):** u_xx = 2, u_x(0) = 0, u(1) = 0 har eksakt løsning u = x² − 1. Fire intervaller, h = 0.25, ukjente U₀–U₃. Fiktiv rand (U₋₁ = U₁): randligningen 2U₁ − 2U₀ = 2h² = 0.125 gir U = −1, −0.9375, −0.75, −0.4375 = eksakt. Naiv framoverdifferanse (U₁ = U₀): U = −0.75, −0.75, −0.625, −0.375 – 0.25 feil i venstre ende, og feil i alle punktene. I kompendiet er den målte konvergensordenen ≈ 2 for fiktiv rand og ≈ 1 for framoverdifferansen.

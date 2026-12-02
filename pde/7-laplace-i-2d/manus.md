# Manus: Laplace i 2D – fempunktsformelen og iterasjon

**Tema: Partielle differensialligninger · undertema: Endelige differanser · ca. 3–3.5 min ferdig film (ca. 300 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.3.5 og §3.3.3)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`.

Tre idéer: (1) i 2D er det samme oppskrift – nå er det en ekte PDE, og hvert punkt får fire naboer (fempunktsformelen), (2) for Laplace betyr det: hvert punkt er gjennomsnittet av naboene sine, (3) systemet blir enormt, så vi itererer i stedet: Jacobi og Gauss-Seidel.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «RVP: ligningssystem».

> Hva er temperaturen midt på en plate som er hundre grader på den ene kanten, og null grader på de tre andre? Svaret er overraskende enkelt.

**[Du: hold en tenkt plate mellom hendene; ved «overraskende enkelt»: løftede øyenbryn.]**
*På skjermen:* En kvadratisk plate. Øvre kant gløder rødt «100 °C», de andre kantene blå «0 °C». Et stort «?» midt på.

### 1. Fempunktsformelen (0:00–1:10)
*Kartet:* lyser på «RVP: ligningssystem».

> Nå har vi en ekte PDE: Temperaturen u avhenger av både x og y. I likevekt gjelder Laplace-ligningen: u x x pluss u y y er lik null.
> Oppskriften er den samme som før. Vi legger et rutenett over plata, med samme avstand h i begge retninger. Og så bytter vi begge de andrederiverte med differanser – én i x-retning og én i y-retning.
> Legger vi dem sammen, får vi fempunktsformelen: Hvert punkt er koblet til fire naboer – vest, øst, sør og nord.
> Og for Laplace sier den noe vakkert: Fire ganger U i j er lik summen av de fire naboene. Hvert punkt er altså *gjennomsnittet* av naboene sine. Derfor kan det ikke være noen topper eller daler inne i plata – bare på randen.

**[Du: vis fire retninger med hånda. Ved «gjennomsnittet»: hendene som en vektskål.]**
*På skjermen:*
1. Plata med «u_xx + u_yy = 0» stort over.
2. Et rutenett (3 × 3 indre punkter, h = 0.25) legges over plata (pop for hver linje). Randpunktene er oransje (100 øverst, 0 ellers), de indre turkise og tomme.
3. Den grønne boksen for u_xx flyr inn vannrett, og en for u_yy loddrett. De smelter sammen til et pluss-formet stensil med fem prikker: «U_{i−1,j} + U_{i+1,j} + U_{i,j−1} + U_{i,j+1} − 4U_{i,j} = 0» (vannrett skrevet, ingen brøk etter at vi har ganget med h²). Lapp: «fempunktsformelen».
4. Formelen stokkes om (pop): «U_{i,j} = ¼(sum av de fire naboene)» – med vannrett brøkstrek: (V + Ø + S + N) over 4. Lapp: «gjennomsnittet av naboene».

### 2. For stort til å løse direkte – iterer! (1:10–2:40)
*Kartet:* lyser på «RVP: ligningssystem».

> I prinsippet kan vi stille opp alt som A ganger U lik b, akkurat som i én dimensjon. Men med hundre ganger hundre punkter blir det ti tusen ukjente – og en matrise med hundre millioner tall, nesten alle null.
> I stedet bruker vi gjennomsnittet direkte. Vi gjetter, for eksempel null grader overalt. Så går vi gjennom alle punktene og setter hvert punkt lik gjennomsnittet av de fire naboene. Det er én runde. Og så gjentar vi.
> I Jacobi-iterasjon regner vi ut hele den nye runden bare fra den *gamle* runden. Etter første runde har derfor bare punktene ved den varme kanten fått varme: hundre delt på fire, tjuefem grader. Resten er fortsatt null. Varmen siver bare ett punkt innover per runde.
> I Gauss-Seidel bruker vi de nye verdiene med en gang de er regnet ut. Da får nabopunktet nyte godt av varmen allerede i samme runde – og varmen når helt ned til bunnen på første runde. Det går omtrent dobbelt så fort: tjueåtte runder mot femten.
> Og midtpunktet? Tjuefem grader. Det er rett og slett gjennomsnittet av de fire kantene!

**[Du: ved «hundre millioner»: grip deg til hodet. Ved «og gjentar»: tegn sirkler med pekefingeren. Ved «dobbelt så fort»: to fingre. Ved «tjuefem grader»: pek på midten av tavla.]**
*På skjermen:*
1. En kjempestor matrise ruller inn og fyller hele tavla (lyd: «ruuumble»), nesten bare grå nuller, med en tynn stripe tall på diagonalene. «10⁴ ukjente · 10⁸ tall» i gult. Den krølles sammen og kastes (krølle-lyd).
2. **Én runde:** Rutenettet igjen (3 × 3 indre punkter, alle «0», blå). En lysende «markør» går gjennom punktene rad for rad. I punktet den står på, lyser de fire naboene opp, fire små piler går inn mot punktet, og tallet regnes ut som (V + Ø + S + N)/4 (vannrett brøkstrek) før det smetter inn i punktet (tikk).
3. **Jacobi og Gauss-Seidel side om side** (to små rutenett, «gammel» runde i grått og «ny» runde i farge):
   - **Jacobi:** pilene henter *bare* fra det grå (gamle) nettet. Etter runde 1: øverste rad 25, 25, 25 – resten 0. Etter runde 2: 31, 38, 31 / 6, 6, 6 / 0, 0, 0. Varmen kryper én rad ned per runde.
   - **Gauss-Seidel:** pilene henter fra det nye nettet så snart et punkt er oppdatert (det punktet lyser grønt). Etter runde 1: 25, 31, 33 / 6, 9, 11 / 2, 3, 3 – varmen er helt nede allerede.
   - Tellere under hvert nett: «Jacobi: 28 runder» og «Gauss-Seidel: 15 runder» (toleranse 10⁻³); Gauss-Seidel blir ferdig først (pling).
4. Sluttbildet (fargekart): øverst 43, 53, 43 · midten 19, 25, 19 · nederst 7, 10, 7 (°C). Midtpunktet blinker grønt: «25 °C = (100 + 0 + 0 + 0)/4» (vannrett brøkstrek).

### 3. Avslutning (2:40–2:55)
*Kartet:* lyser på «RVP: ligningssystem».

> Så: I to dimensjoner er hvert punkt gjennomsnittet av fire naboer – og vi finner løsningen ved å la punktene snakke med naboene sine, om og om igjen. Prøv deg på noen oppgaver!

**[Du: pek ned mot oppgavene.]**
*På skjermen:* Pluss-stensilet og det ferdige fargekartet. Fysikkhjelp-logoen.

---

**Tall (regnet i Python):** Laplace på enhetskvadratet, 3 × 3 indre punkter (h = 0.25), øvre kant 100 °C, de andre 0 °C. Løsning: øverst 42.86, 52.68, 42.86 · midten 18.75, 25.00, 18.75 · nederst 7.14, 9.82, 7.14. Midtpunktet = 25 eksakt (superposisjon: med 100 °C på alle fire kanter blir alt 100, og symmetrien gir en firedel). Jacobi fra null: runde 1 øverste rad 25, 25, 25; runde 2: 31.2, 37.5, 31.2 / 6.2, 6.2, 6.2. Gauss-Seidel (rad for rad, venstre → høyre), runde 1: 25.0, 31.2, 32.8 / 6.2, 9.4, 10.5 / 1.6, 2.7, 3.3. Iterasjoner til endringen < 10⁻³: Jacobi 28, Gauss-Seidel 15 (kompendiets 1D-eksempel: 398 mot 201). 100 × 100 punkter: 10⁴ ukjente, matrise med 10⁸ elementer, høyst 5 · 10⁴ forskjellige fra null.

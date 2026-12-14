# Manus: Varmeligningen – marsjere i tid

**Tema: Partielle differensialligninger · undertema: Endelige differanser · ca. 4 min ferdig film (ca. 430 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.3.6)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`.

Tre idéer: (1) semi-diskretisering: diskretiser rommet først – da får hvert punkt sin egen ODE i tid, og vi marsjerer steg for steg, (2) eksplisitt Euler er et vektet gjennomsnitt, så r ≤ ½ (r ≤ ¼ i 2D), ellers eksploderer det, (3) implisitt: et ligningssystem per steg, men stabilt for alle tidssteg.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Hittil har ingenting endret seg med tiden. Nå setter vi klokka i gang – og ser hva som skjer hvis vi går litt for fort.

**[Du: se på klokka (eller armen) ved «setter vi klokka i gang»; løft øyenbrynene ved «litt for fort».]**
*På skjermen:* En klokke som tikker. En stav med en varm flekk som smelter pent ut – så begynner den å sage opp og ned, og utslagene vokser ut av bildet (lyd: alarm). «?!» spretter inn.

### 1. Rommet først, så tiden (0:00–1:00)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Varmeligningen, u t lik u x x, har både rom og tid. Trikset er å ta dem én om gangen.
> Først rommet: Vi diskretiserer staven som før og bytter u x x med differansen. Da har hvert punkt sin egen temperatur, som bare avhenger av tiden – og den endrer seg etter hvor mye punktet avviker fra naboene sine. Vi har fått en vanlig differensialligning for hvert punkt.
> Så tiden: Vi tar små steg, delta t, med Eulers metode. Den nye temperaturen er den gamle, pluss r ganger differansen, der r er delta t delt på h i andre.
> Alt på høyre side kjenner vi allerede. Den nye verdien står alene og kan regnes rett ut, punkt for punkt. Det er det som kalles en *eksplisitt* metode.

**[Du: ved «én om gangen»: én finger, så to. Ved «små steg»: gå to små skritt på stedet.]**
*På skjermen:*
1. Staven (elleve punkter) med en varm «firkant» i midten (rødt) og kalde ender (blått). «u_t = u_xx» stort over.
2. Den grønne boksen for u_xx flyr inn i hvert punkt; hvert punkt får sin egen lille klokke: «U_i(t)».
3. Et rutenett med tid oppover: rad n (kjent, fylt) og rad n + 1 (tom). Grønn boks: «U_i^{n+1} = U_i^n + r(U_{i+1}^n − 2U_i^n + U_{i−1}^n)», og under: «r = Δt/h²» (vannrett brøkstrek).
4. Tre fylte prikker i rad n sender piler opp til ett tomt punkt i rad n + 1 (pling når det fylles). Rad n + 1 fylles ett punkt om gangen. Ved «eksplisitt»: høyresiden i formelen lyser opp som «kjent» (rad n), U_i^{n+1} står alene til venstre – ordet «eksplisitt» skrives under.

### 2. Hvorfor r ≤ ½ (1:00–2:20)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Men pass på! Stokk om formelen: Den nye verdien er r ganger venstre nabo, pluss én minus to r ganger seg selv, pluss r ganger høyre nabo. Et *vektet gjennomsnitt*.
> Så lenge vektene er positive, kan det ikke dukke opp nye topper. Varmen bare jevner seg ut. Men er r større enn en halv, blir vekten på punktet selv negativ: Jo varmere nå, jo kaldere neste gang. Det svinger – og det vokser.
> Med r lik null komma fire smelter flekken pent ut. Med null komma seks sager det – og etter førti steg er tallene oppe i nesten to millioner!
> I to dimensjoner har hvert punkt fire naboer, så kravet blir enda strengere: r høyst en firedel.

**[Du: ved «vektet gjennomsnitt»: en vektskål med hendene. Ved «svinger – og det vokser»: hånda som hopper opp og ned, større og større. Ved «to millioner»: grip deg til hodet.]**
*På skjermen:*
1. Formelen stokkes om med popp: «U_i^{n+1} = r·U_{i−1}^n + (1 − 2r)·U_i^n + r·U_{i+1}^n» – vektene i gult.
2. Tre søyler viser vektene. Når r dras forbi ½, krysser den midterste søylen null og blir rød (lyd: knirk). Grønn boks: «r ≤ ½ (1D)».
3. To ruter side om side, tikk-lyd for hvert steg: «r = 0.4» – firkanten glattes pent ut; «r = 0.6» – kurven blir sagtakket, aksen må zoome ut (alarm), og en teller ruller opp mot «1.8 · 10⁶».
   Ved «det svinger – og det vokser»: verste tilfelle vises rent – en sagtann (opp, ned, opp …). Hver topp har to daler som naboer, så den nye verdien blir toppen ganget med (1 − 4r): «r = 0.4: × (−0.6)» krymper og bytter side; «r = 0.6: × (−1.4)» vokser og bytter side.
4. Et lite pluss-stensil (fem prikker): «2D: r ≤ ¼» (med Δx = Δy) – ved siden av den grønne boksen «1D: r ≤ ½», så begge står samtidig.

### 3. Implisitt – og hvorfor det er stabilt (2:20–3:30)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Vil du slippe denne grensen, bruker du verdiene i *neste* tidssteg i differansen. Da står den nye verdien ikke lenger alene: Hver ligning har tre ukjente – punktet og de to nye naboene. Den nye verdien er bare gitt *implisitt*, gjemt i et ligningssystem, som vi må løse i hvert eneste steg.
> Men hvorfor er det stabilt? Stokk om igjen: Den nye verdien er den gamle, pluss r ganger hver av de *nye* naboene – alt delt på én pluss to r. Også et vektet gjennomsnitt! Men nå er alle vektene positive, uansett hvor stor r er.
> Eksplisitt ser på naboene slik de *var*, og med store steg overreagerer den. Implisitt ser på hvor naboene *havner* – og lander i balanse. Sagtanna som eksploderte i stad, krymper nå i hvert steg, selv med r lik fem.
> Kort sagt: Eksplisitt er billig, men krever små steg. Implisitt koster et ligningssystem per steg, men tåler store steg. Prøv deg på noen oppgaver!

**[Du: ved «tre ukjente»: hendene flettet i hverandre. Ved «vektet gjennomsnitt»: vektskåla med hendene igjen. Ved «slik de var»: se over skulderen bakover; ved «hvor naboene havner»: se fremover. Ved «kort sagt»: én hånd for hver. Pek ned mot oppgavene til slutt.]**
*På skjermen:*
1. Stensilet snus: én fylt prikk i rad n, tre tomme i rad n + 1 bundet sammen med strek. I formelen flytter U_{i−1}^{n+1} og U_{i+1}^{n+1} over til venstre side ved siden av U_i^{n+1} (tre ukjente – ingen står alene). Hele rad n + 1 lenkes til en kjede, og en tridiagonal matrise spretter opp (pop). Ved «implisitt» skrives ordet under.
2. Ved «stokk om igjen»: ligningen «(1 + 2r)·U_i^{n+1} − r·U_{i−1}^{n+1} − r·U_{i+1}^{n+1} = U_i^n» masseres: de to naboleddene hopper over til høyre side, og (1 + 2r) flytter ned som felles nevner: «U_i^{n+1} = (U_i^n + r·U_{i−1}^{n+1} + r·U_{i+1}^{n+1}) / (1 + 2r)» (vannrett brøkstrek). Vektene lyser i gult: 1/(1 + 2r), r/(1 + 2r), r/(1 + 2r), og en liten lapp «sum = 1».
3. Vektsøylene fra del 2 kommer tilbake, nå to sett side om side: «eksplisitt» (r, 1 − 2r, r) og «implisitt» (r, 1, r)/(1 + 2r). En glidebryter for r går fra 0 til 5: den midterste eksplisitte søylen krysser null og blir rød ved ½ (knirk), mens alle de implisitte søylene holder seg over null hele veien (den midterste blir lav, men aldri negativ) – grønn hake.
4. Ved «slik de var» / «hvor naboene havner»: to små piler fra punktet, én bakover til rad n (eksplisitt), én sidelengs til naboene i rad n + 1 (implisitt).
5. Sagtanna fra del 2, to ruter side om side med tikk-lyd: «eksplisitt, r = 0.6: × (−1.4) per steg» – vokser og bytter side; «implisitt, r = 5: × 0.05 per steg» – flater ut nesten med én gang. Grønn boks: «implisitt: stabil for alle Δt ✓».
6. Til slutt to små ikoner side om side: pil opp «eksplisitt: billig, små steg» og pil ned «implisitt: ligningssystem, store steg».

---

**Tall (regnet i Python):** u_t = u_xx, h = 0.1 (elleve punkter), U = 100 i nodene 3–7 og 0 ellers, 40 steg: Δt = 0.004 (r = 0.4) gir maks 18.3; Δt = 0.006 (r = 0.6) gir maks 1.8 · 10⁶. Sagtannfeilen (−1)^i ε forsterkes med G = 1 − 4r per steg (|G| ≤ 1 ⇔ r ≤ ½); i 2D sjakkbrett, G = 1 − 8r ⇒ r ≤ ¼ (kompendiet §3.3.6). Implisitt: U_i^{n+1} = (U_i^n + r(U_{i−1}^{n+1} + U_{i+1}^{n+1}))/(1 + 2r), alle vekter positive for alle r; sagtann G = 1/(1 + 4r): 0.29 ved r = 0.6, 0.05 ved r = 5. Samme flekk implisitt: r = 0.6 gir maks 9.2 etter 40 steg; r = 5 gir maks 64.7 etter ett steg og 27.6 etter tre (regnet 14. desember 2026).

# Manus: Leapfrog – bølgeligningen steg for steg

**Tema: Partielle differensialligninger · undertema: Endelige differanser · ca. 4 min ferdig film (ca. 528 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.3.7)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`.

**Rekvisitt:** en strikk eller et hoppetau (gitarstreng), og en penn å slippe.

Tre idéer: (1) bølgeligningen er Newtons lov for hver bit av strengen – akselerasjonen er krumningen – og leapfrog er «fortsett med samme fart, pluss en dytt fra krumningen», (2) oppstart: det andre tidsnivået finnes med posisjon + fart·Δt + ½·akselerasjon·Δt², som for en ball i fritt fall, (3) stabilitet: r = cΔt/Δx ≤ 1 – bølgen må ikke rekke lenger enn én rute per steg, ellers ser ikke metoden det den trenger.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Hvordan beregner en datamaskin hvordan en gitarstreng svinger? Jo, ved å løse bølgelikningen, ett tidssteg av gangen. Men gjør vi tidssteget bare litt for langt, eksploderer svaret!

**[Du: hold en ekte strikk stramt mellom hendene, foran deg (godt synlig). Plukk på den ved «gitarstreng svinger». Ved «eksploderer»: se bakover på tavla, der den tegnede strengen eksploderer, og rist på hodet.]**
*På skjermen:* En tegnet streng som svinger pent, med en liten teller «steg 1, 2, 3 …» – så blir den sagtakket og flyr ut av bildet (lyd: «BOING» + knus). «?!».

### 1. Akselerasjon er krumning (0:00–0:50)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Bølgeligningen er u t t lik c i andre ganger u x x. Det er egentlig bare Newtons andre lov for hver lille bit av strengen. u t t er akselerasjonen. u x x er krumningen: Der strengen bøyer seg, drar strammingen den tilbake mot den rette linja.
> Det er derfor Eulers metode fra varmeligningen ikke passer direkte: Der hadde vi farten, u t. Her har vi akselerasjonen.

**[Du: hold strikken stram og dytt midten ned med en finger – «der den bøyer seg» – og slipp, så den spretter tilbake.]**
*På skjermen:*
1. Strengen mellom to fester (oransje), «u_tt = c²·u_xx» stort over.
2. Pilene kobler «u_tt» ↔ «akselerasjon» og «u_xx» ↔ «krumning» (når ordene sies).
3. Strengen bøyes ned i midten; små røde krefter (piler) på hver bit peker mot den rette linja – størst der den bøyer mest, null der den er rett. Strengen spretter tilbake (boing).
4. Ved «Newtons andre lov» står det i grått under: «u_tt = c²·u_xx  ↔  a = F/m, c² = stramming/masse per lengde» (kort, så det ikke blir en utledning).

### 2. Fortsett med samme fart – pluss en dytt (0:50–1:50)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> I stedet må vi bruke sentraldifferansen for den andrederiverte to ganger: i rommet for krumningen, og i tiden for akselerasjonen. Løser vi for den nye verdien, får vi: *dette* , hvor r er gitt ved *dette*. 
> Se på de to første leddene: to ganger nå, minus forrige gang. Det er det samme som nå, pluss forskjellen mellom nå og forrige gang. Og den forskjellen er hvor langt punktet flyttet seg i forrige steg. Uten det siste leddet flytter punktet seg altså like langt igjen – det fortsetter med samme fart. Det siste leddet er dytten fra krumningen.
> Den nye verdien står alene, så metoden er eksplisitt. Men legg merke til: For å finne neste bilde av strengen trenger vi *to* bilder – slik den ser ut nå, og slik den så ut ett steg tidligere. Forskjellen mellom dem er farten. Steget går fra forrige bilde til neste – med støtte fra steget i midten. Akkurat som når barn leker bukken: Du hopper over den i midten, med hendene på ryggen hans. Derfor heter metoden hoppe-bukk, eller leapfrog.

**[Du: ved «samme fart»: før hånda jevnt fremover; ved «dytt»: et lite puff med den andre hånda. Ved «leker bukken»: et lite hopp (eller en hånd som hopper over den andre).]**
*På skjermen:*
1. Den grønne boksen for u_xx står vannrett langs strengen. En lik boks dreies opp og legger seg loddrett, langs tidsaksen: «(U_i^{n+1} − 2U_i^n + U_i^{n−1})/Δt²» (vannrett brøkstrek).
2. De to smelter sammen til grønn boks: «U_i^{n+1} = 2U_i^n − U_i^{n−1} + r²(U_{i+1}^n − 2U_i^n + U_{i−1}^n)», og «r = cΔt/Δx».
3. Ved «de to første leddene»: «2U_i^n − U_i^{n−1}» deles opp med popp til «U_i^n + (U_i^n − U_i^{n−1})». Over leddene: «nå» (kritt), «flyttet sist = fart · Δt» (turkis), «dytt fra krumningen» (oransje) over r²-leddet.
4. Ett punkt på strengen, sett fra siden: en prikk ved nivå n − 1 og n, en stiplet pil som forlenger bevegelsen («samme fart»), og en oransje pil som bøyer den av («dytt») til nivå n + 1.
5. Ved «eksplisitt»: U_i^{n+1} står alene til venstre, alt til høyre lyser som kjent – lappen «eksplisitt» (samme som for varmeligningen).
6. Et rom–tid-rutenett: fem prikker (tre i rad n, én i rad n − 1) sender piler opp til det nye punktet i rad n + 1. En liten tegnet frosk hopper fra rad n − 1 over rad n til rad n + 1 og setter «hendene» ned på punktet i rad n midt i hoppet (lyd: «boing»). Rad n lyser kort som «støtte». Lapp: «leapfrog = bukken».

### 3. Hvordan kommer vi i gang? (1:50–2:35)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> For å starte hele prosedyren trenger vi altså to tidssteg. Hvordan løser vi det dersom det eneste vi kjenner er initialbetingelser: altså fart og posisjon ved t=0?
> Jo, da kjenner vi altså u(x,0) og det neste tidssteget finner vi med Taylorpolynomet – de tre første leddene: posisjonen nå, pluss farten ganger delta t, pluss en halv ganger akselerasjonen ganger delta t i andre. Det er samme formel som for en ball i fritt fall: Over ett lite tidssteg endrer akselerasjonen seg nesten ikke. Farten er startfarten, g, fra initialbetingelsen – slipper vi strengen fra ro, som her, er den null. Og akselerasjonen? Den gir bølgeligningen selv: c i andre ganger krumningen.

**[Du: ved «slipper den»: plukk og slipp strikken. Ved «fritt fall»: slipp noe lite (en penn) fra hånda. Ved «akselerasjonen»: pek på den grønne boksen.]**
*På skjermen:*
1. Strengen plukket som en trekant (rad 0: «U^0 = f»). Rad 1 er tom med et «?».
2. En liten ball faller ved siden av: «s = s₀ + v·t + ½a·t²» i grått. Under bygges Taylorpolynomet ledd for ledd med samme farger (pop): «U^1 = f + Δt·g + ½Δt²·u_tt». Under «g» står «startfart (initialbetingelse)»; så blinker «g = 0 her: sluppet fra ro», og «c²·u_xx» flyr inn i plassen til u_tt. Rad 1 fylles (pling).

### 4. Ikke for store steg: r ≤ 1 (2:35–3:40)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Så marsjerer vi. Men som for varmeligningen er det en grense: r må være høyst én. Altså c delta t høyst delta x.
> Hvorfor? Den nye verdien henter bare informasjon fra nabopunktene – ett punkt til hver side. Men på ett tidssteg flytter den ekte bølgen seg c ganger delta t. Rekker den lenger enn én rute, avhenger det riktige svaret av punkter metoden ikke ser. Da kan den umulig regne riktig.
> Og det blir verre enn feil: Med r lik én komma én blir den raskeste sikk-sakk-bølgen to komma fire ganger større for hvert steg. Etter tjue steg er utslaget over hundre tusen ganger for stort! Med r lik én svinger strengen pent.

**[Du: ved «ett punkt til hver side»: armene ut, én hånd på hver side. Ved «rekker den lenger»: en hånd som springer forbi armen. Ved «hundre tusen»: grip deg til hodet.]**
*På skjermen:*
1. Rom–tid-rutenettet. Fra det nye punktet i rad n + 1 går en grønn trekant ned til de tre punktene i rad n som metoden ser (i − 1, i, i + 1), og en avstandspil «Δx» mellom to av dem. Den ekte bølgen tegnes som to skrå oransje linjer fra det nye punktet ned til rad n, med vannrett avstand «cΔt» til hver side. Når cΔt ≤ Δx, treffer linjene innenfor de tre punktene (hake). Når cΔt > Δx, treffer de utenfor – der dukker et rødt «?» opp på et punkt metoden ikke ser (lyd: knirk). Grønn boks: «cΔt ≤ Δx ⇔ r ≤ 1».
2. Ved «den raskeste sikk-sakk-bølgen»: strengen tegnes som sikk-sakk (opp, ned, opp … mellom punktene). «r = 1.1: × (−2.4) per steg» – den bytter side og vokser for hvert tikk; ved siden av «r = 1: × (−1)» – den bytter side, men holder størrelsen.
3. To strenger side om side med tikk-lyd, samme plukk som i kald start: «r = 1.1» blir sagtakket og flyr ut av bildet (alarm), teller «× 1.2 · 10⁵ etter 20 steg»; «r = 1» svinger pent videre.

### 5. Avslutning (3:40–3:55)
*Kartet:* lyser på «endelige differanser (hele grenen)».

> Så: Akselerasjon er krumning. Fortsett med samme fart, pluss en dytt. Et steg som i fritt fall for å komme i gang. Og r høyst én. Prøv deg på noen oppgaver!

**[Du: fire fingre; pek ned mot oppgavene.]**
*På skjermen:* Fire små tegninger spretter fram etter tur (pop): den bøyde strengen med piler, prikken med «samme fart + dytt», den fallende ballen og frosken med «r ≤ 1».

---

**Tall (regnet i Python):** Streng på [0, 1] med 21 punkter, plukket som en trekant med topp i x = 0.3 og høyde 1, sluppet fra ro (g = 0), faste ender. Leapfrog med oppstart fra Taylorpolynomet: r = 1 – maks utslag holder seg på 1.0 i 120 steg; r = 1.1 – maks utslag 1.2 · 10⁵ etter 20 steg (4.9 · 10²⁷ etter 80). (Rettet 8. desember 2026, regnet på nytt i Python.) CFL-betingelse i 1D: r ≤ 1; i 2D: r ≤ 1/√2 (kompendiet §3.3.7). Sagtann (−1)^i: forsterkning G fra G² − (2 − 4r²)G + 1 = 0: r = 1 gir G = −1 (dobbel rot), r = 1.1 gir G = −2.43 (og −0.41) (regnet 14. desember 2026).

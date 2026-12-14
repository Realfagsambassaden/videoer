# Manus: Endelig volum i 2D og i tid

**Tema: Partielle differensialligninger · undertema: Endelig volum-metoden i 2D og for tidsavhengige problemer · ca. 4–4.5 min ferdig film (ca. 546 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.6–3.8)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.
**Grunnlag:** foilene F25–F26.

**Grafisk språk:** se `pde/LESMEG.md` (kartet, faste farger, formler som bygges). Gangen er alltid fra det generelle til det konkrete.

Tre idéer: (1) i 2D får hver celle fire naboer – ellers er alt som før, (2) i tid blir den nye temperaturen et vektet gjennomsnitt av de gamle, (3) vektene må være positive, og randcellene bestemmer hvor stort tidssteget kan være.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «endelig volum → 2D · tid».

> Vi skal nå bruke endelig volum på varme i ei plate – først i to dimensjoner, så når tiden går. Og se hva som skjer hvis vi går litt for fort!

**[Du: se på klokka (eller armen) ved «lar vi klokka gå»; løft øyenbrynene ved «litt for fort».]**
*På skjermen:* En klokke som tikker. En rad med celler som skifter fra rødt mot blått – så begynner én celle ytterst å blinke rødt–blått–rødt (lyd: alarm). «?!» spretter inn.

### 1. To dimensjoner: fire naboer (0:00–1:05)
*Kartet:* lyser på «2D».

> I to dimensjoner får hver celle fire naboer: vest, øst, sør og nord. Ligningen er den samme – bare med to ledd til.
> Langs veggene klipper vi koblingene akkurat som i én dimensjon. Og et hjørne ligger inntil *to* vegger, så det får et bidrag fra hver.
> Ta en plate i tre ganger fire celler. Fra vest strømmer det inn en kjent varmefluks – den går rett inn i S u. Sør og øst er isolert, og nord holdes på hundre grader. Løsningen er varmest der varmen kommer inn, to hundre og seksti grader, og kaldest ved den kalde nordveggen.
> Og sjekken: Fire celler tar inn fem hundre watt hver. Nøyaktig to tusen watt går ut gjennom nord. Bevart!

**[Du: vis fire retninger med hånda (vest, øst, sør, nord); pek på hjørnet på tavla ved «to vegger». Ved «Bevart!»: armene opp.]**
*På skjermen:* Tittel «Endelig volum i 2D og i tid» (oransje). Celle P med fire naboer W, E, S, N og fire røde flukspiler (pop × 4). Formelen fra 1D får to nye ledd som flyr inn: «a_P T_P = a_W T_W + a_E T_E + a_S T_S + a_N T_N + S^u». Et 3 × 4-gitter: gule piler inn fra vest «500 kW/m²», grått i sør og øst «isolert», blå nordvegg «100 °C», hjørnet oppe til venstre blinker «to bidrag». Varmekartet fylles celle for celle (blått → rødt) med 260 °C nederst til venstre og 124 °C oppe til høyre. Ved «S u»: de fire vestcellene får «S^u += 500 W» (gul). En vekt: «inn 4 · 500 W = 2000 W» = «ut 2000 W» (pling). Kort glimt av matrisen (12 × 12): fem diagonaler i stedet for tre – samme mønster som Laplace i 2D.

### 2. Tid: et vektet gjennomsnitt (1:05–2:10)
*Kartet:* lyser på «tid».

> Nå går klokka, så endringen i cellen er ikke null lenger. Den er varmekapasiteten ganger hvor mye temperaturen endrer seg, delt på tidssteget.
> Det enkleste er å regne fluksene med temperaturene vi har *nå*. Da kan vi regne ut den nye temperaturen direkte, celle for celle. Det kalles et eksplisitt skjema.
> Ordner vi ligningen, ser vi noe fint: Den nye temperaturen er et vektet gjennomsnitt – litt av den gamle temperaturen i cellen, og litt fra hver nabo. Vektene summerer seg til én.
> Så lenge alle vektene er positive, kan det ikke dukke opp nye topper eller daler. Varmen bare jevner seg ut.

**[Du: ved «vektet gjennomsnitt»: hendene som en vektskål som balanserer; ved «jevner seg ut»: flat hånd som glatter ut.]**
*På skjermen:* Tidsakse t_n → t_{n+1} med «Δt». «endring = ρcΔV (T_P^{n+1} − T_P^n)/Δt» bygges ut fra «endring = inn − ut + produksjon». Formelen bygges (i 1D for enkelhets skyld): «a_P⁰ (T_P^{n+1} − T_P^n) = a_W (T_W^n − T_P^n) + a_E (T_E^n − T_P^n) + S^u + S_P T_P^n» med «a_P⁰ = ρcΔV/Δt» (varmekapasitet / Δt) lyst opp ved «delt på tidssteget»; T_P^n-leddene samles (popp). Grønn boks: «a_P⁰ T_P^{n+1} = a_W T_W^n + a_E T_E^n + (a_P⁰ − a_W − a_E + S_P) T_P^n + S^u», «a_P⁰ = ρcΔV/Δt». Så tre piler inn mot T_P^{n+1} med vektene «a_W/a_P⁰», «a_E/a_P⁰» og «(a_P⁰ − a_W − a_E + S_P)/a_P⁰», og en vektskål. Ved «ordner vi ligningen»: begge sider deles på a_P⁰ (popp). Ved «summerer seg til én»: de tre vektene legges sammen → «= 1» (med S_P = 0). Verdiene marsjerer mot høyre (tikk, tikk, tikk).

### 3. Tidssteget ved randen (2:10–3:15)
*Kartet:* lyser på «tid (stabilitet)».

> Men vekten på cellen selv er det som blir igjen av én når naboene har fått sitt. Og naboenes vekter vokser med tidssteget. Blir tidssteget for stort, blir vekten på cellen selv negativ: Er cellen varm nå, blir den for kald neste gang – og så for varm igjen. Det svinger, og det vokser.
> Og se på randcellen! Der er koblingen mot randen to a, så naboene trekker med a pluss to a – tre a i stedet for to a. Den som er koblet sterkest til omgivelsene, endrer seg raskest – og tåler derfor store tidssteg dårligst. Ta en plate som er to hundre grader, og sett den ene siden plutselig til null. Da endrer temperaturen seg bare i én retning, så det holder å regne på én rad med celler – i én dimensjon. For de indre cellene er vekten positiv opp til åtte sekunder – i 2D, med fire naboer, bare halvparten – for randcellen bare opp til fem komma tre tre.
> Med to sekunder kryper kulda pent innover. Med ti sekunder blir randcellen kaldere enn veggen allerede i første steg – og så svinger det, og vokser, fra randen og innover.
> Vil du slippe denne grensen, kan du bruke et *implisitt* skjema i stedet: Da regnes fluksene med de nye, ukjente temperaturene, og du må løse et ligningssystem i hvert steg. Men ordner vi ligningen, blir den nye temperaturen et vektet gjennomsnitt av den gamle temperaturen i cellen og de *nye* temperaturene i naboene. Nå trekkes ingenting fra – alle vektene er positive, uansett tidssteg. Derfor er det stabilt. Nøyaktig blir det fortsatt bare med små steg.

**[Du: ved «svinger, og det vokser»: hånda som hopper opp og ned, større og større. Pek på randcellen på tavla. Ved «fem komma tre tre»: grimase. Ved «implisitt»: hendene flettet i hverandre (alt henger sammen).]**
*På skjermen:* Vekten «(a_P⁰ − a_W − a_E)/a_P⁰» lyser; «a_P⁰ = ρcΔV/Δt» med en glidebryter for Δt – når Δt øker, krymper a_P⁰, og den midterste vekten krymper og blir rød og negativ; en graf som sager opp og ned med økende utslag (lyd: «boing-boing-BOING»). Grønn boks: «a_P⁰ ≥ a_W + a_E − S_P». Plata (rød, «200 °C») med østkanten som blir blå; én rad celler lyser og trekkes ut – lapp «1D: varierer bare i x». Fem celler (alle røde, «200 °C»), vestvegg isolert, østveggen blir blå «0 °C» (lyd: «klang»). Tabell over når vekten er positiv (1D): «celle mot isolert vegg: Δt ≤ 16 s · indre celler: Δt ≤ 8 s · randcelle: Δt ≤ 5.33 s» (den siste i gult). Under, mindre: «2D, indre celle (fire naboer): Δt ≤ 4 s». To animasjoner side om side med tikk-lyd: «Δt = 2 s» – fargene glir pent fra rødt til blått fra øst; «Δt = 10 s» – randcellen blir blå forbi 0 (−50 °C i første steg), så blinker den rødt–blått med økende utslag som brer seg innover, og grafen får sagtenner (alarm). Tall (Python): 200, 200, 200, 200, −50 → 200, 200, 200, 44, 169 → … . Ved «implisitt»: grønn boks «a_P T_P^{n+1} = a_W T_W^{n+1} + a_E T_E^{n+1} + a_P⁰ T_P^n + S^u», «a_P = a_P⁰ + a_W + a_E − S_P» (ingen minus foran a_W og a_E). Vektene «a_W/a_P», «a_E/a_P», «a_P⁰/a_P» lyser grønt med «> 0 for alle Δt» (hake). Ved siden av den eksplisitte vekten «(a_P⁰ − a_W − a_E)/a_P⁰» med minuset i rødt, til sammenligning. Kort: «Δt = 10 s, implisitt» – kulda kryper pent innover (pling).

### 4. Avslutning (3:15–3:30)
*Kartet:* lyser på «endelig volum → 1D · 2D · tid».

> Så: fire naboer i 2D, et vektet gjennomsnitt i tid – og pass på tidssteget, særlig ved randen. Prøv deg på noen oppgaver!

**[Du: tre fingre; pek ned mot oppgavene til slutt.]**
*På skjermen:* Tre små tegninger spretter fram etter tur (pop): cellen med fire naboer, vektskåla, randcellen med gul «Δt».

---

**Tall (regnet i Python):** 2D-plata: κA/δx = 1000 · (0.1 · 0.01)/0.1 = 10; vest q_V A = 5.0 · 10⁵ · 0.1 · 0.01 = 500 W per celle; nordvegg 2κA/δy = 20, S^u = 2000. Løsning (nord øverst): 146.3, 129.7, 124.0 / 205.6, 178.2, 166.2 / 242.3, 211.2, 196.5 / 260.0, 227.8, 212.2 °C. Energibalanse 4 · 500 W = 2000 W. Tidsdelen: κA/δx = 10 · 1/0.004 = 2500, ρcAδx = 10 · 10⁶ · 0.004 = 4.0 · 10⁴; grenser for positive vekter: isolert celle 4.0 · 10⁴/2500 = 16 s, indre 4.0 · 10⁴/5000 = 8 s, randcelle med T = 0: 4.0 · 10⁴/7500 = 5.33 s. Faktisk ustabilitet (spektralradius > 1) for fem celler: Δt > ca. 8.1 s. Med Δt = 6 s er vekten til randcellen negativ, men løsningen er fortsatt stabil (bare en liten ny topp), så eksempelet bruker 10 s (spektralradius 1.44).

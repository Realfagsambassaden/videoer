# Manus: Leapfrog – bølgeligningen steg for steg

**Tema: Partielle differensialligninger · undertema: Endelige differanser · ca. 3–3.5 min ferdig film (ca. 300 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.3.7)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`.

**Rekvisitt:** en strikk eller et hoppetau (gitarstreng).

Tre idéer: (1) sentraldifferansen for den andrederiverte i både rom og tid – den nye verdien trenger to tidligere tidsnivåer (bukken hopper), (2) oppstart: det andre nivået finnes med et Taylorpolynom og selve PDE-en, (3) stabilitet: r = cΔt/Δx ≤ 1 – bølgen må ikke rekke lenger enn én rute per steg.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> En gitarstreng på en datamaskin. Ta ett bitte lite for langt steg i tid – og strengen eksploderer!

**[Du: plukk på strikken; ved «eksploderer»: slipp den og rist på hånda.]**
*På skjermen:* En streng som svinger pent – så blir den sagtakket og flyr ut av bildet (lyd: «BOING» + knus). «?!».

### 1. Sentraldifferanse i tid også (0:00–1:10)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Bølgeligningen er u t t lik c i andre ganger u x x. Den har den andrederiverte i tid, ikke den førstederiverte – så Eulers metode passer ikke direkte.
> Men vi har jo en god formel for andrederiverte! Vi bruker den samme sentraldifferansen to ganger: én gang i rommet og én gang i tiden.
> Løser vi for den nye verdien, får vi: to ganger verdien nå, minus verdien forrige gang, pluss r i andre ganger differansen i rommet. Her er r lik c delta t delt på delta x.
> Legg merke til at vi trenger *to* tidligere tidsnivåer: nå og forrige gang. Den nye verdien hopper over den gamle, som når barn leker bukken. Derfor heter metoden leapfrog.

**[Du: ved «to ganger»: to fingre. Ved «leker bukken»: et lite hopp (eller en hånd som hopper over den andre).]**
*På skjermen:*
1. Strengen mellom to fester (oransje), «u_tt = c²·u_xx» stort over.
2. Den grønne boksen for u_xx står vannrett langs strengen. En lik boks dreies opp og legger seg loddrett, langs tidsaksen: «(U_i^{n+1} − 2U_i^n + U_i^{n−1})/Δt²» (vannrett brøkstrek).
3. De to smelter sammen til grønn boks: «U_i^{n+1} = 2U_i^n − U_i^{n−1} + r²(U_{i+1}^n − 2U_i^n + U_{i−1}^n)», og «r = cΔt/Δx».
4. Et rom–tid-rutenett: fem prikker (tre i rad n, én i rad n − 1) sender piler opp til det nye punktet i rad n + 1. En liten tegnet frosk hopper fra rad n − 1 over rad n til rad n + 1 (lyd: «boing»). Lapp: «leapfrog».

### 2. Hvordan kommer vi i gang? (1:10–2:00)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Men da trenger vi to tidsnivåer for å starte, og vi kjenner bare formen strengen har når vi slipper den.
> Vi lager det neste nivået med et Taylorpolynom: posisjonen nå, pluss farten ganger delta t, pluss en halv ganger akselerasjonen ganger delta t i andre. Og akselerasjonen? Den gir bølgeligningen selv: u t t er c i andre ganger u x x.

**[Du: ved «slipper den»: plukk og slipp strikken. Ved «akselerasjonen»: pek på den grønne boksen.]**
*På skjermen:*
1. Strengen plukket som en trekant (rad 0: «U^0 = f»). Rad 1 er tom med et «?».
2. Taylorpolynomet bygges ledd for ledd (pop): «u(x, Δt) ≈ f + Δt·g + ½Δt²·u_tt». Fra bølgeligningen flyr «c²·u_xx» inn i plassen til u_tt. Rad 1 fylles (pling).

### 3. Ikke for store steg: r ≤ 1 (2:00–3:00)
*Kartet:* lyser på «tid: eksplisitt · implisitt».

> Så marsjerer vi. Men også her er det en grense: r må være høyst én. Altså c delta t høyst delta x.
> Hvorfor? I hvert steg kan den nye verdien bare hente informasjon fra nabopunktene. Men på ett tidssteg flytter bølgen seg c ganger delta t. Rekker bølgen lenger enn én rute, kan ikke metoden henge med – og den eksploderer.
> Med r lik én beveger strengen seg pent. Med r lik én komma én er utslaget over hundre tusen ganger større etter bare tjue steg!

**[Du: ved «høyst én»: én finger. Ved «rekker bølgen lenger»: en hånd som springer fra deg. Ved «hundre tusen»: grip deg til hodet.]**
*På skjermen:*
1. Rom–tid-rutenettet. En skrå linje (bølgen) fra et punkt: når den holder seg innenfor nabopunktene i neste rad, lyser det grønt; når r > 1 og linja går utenfor, blir det rødt (lyd: knirk). Grønn boks: «r = cΔt/Δx ≤ 1».
2. To strenger side om side med tikk-lyd: «r = 1» svinger pent; «r = 1.1» blir sagtakket og flyr ut av bildet (alarm), teller «× 1.2 · 10⁵ etter 20 steg».

### 4. Avslutning (3:00–3:15)
*Kartet:* lyser på «endelige differanser (hele grenen)».

> Så: Sentraldifferanse i rom og tid, et Taylorsteg for å komme i gang, og r høyst én. Prøv deg på noen oppgaver!

**[Du: tre fingre; pek ned mot oppgavene.]**
*På skjermen:* Frosken, den grønne boksen og «r ≤ 1» spretter fram etter tur (pop).

---

**Tall (regnet i Python):** Streng på [0, 1] med 21 punkter, plukket som en trekant med topp i x = 0.3 og høyde 1, sluppet fra ro (g = 0), faste ender. Leapfrog med oppstart fra Taylorpolynomet: r = 1 – maks utslag holder seg på 1.0 i 120 steg; r = 1.1 – maks utslag 1.2 · 10⁵ etter 20 steg (4.9 · 10²⁷ etter 80). (Rettet 8. desember 2026, regnet på nytt i Python.) CFL-betingelse i 1D: r ≤ 1; i 2D: r ≤ 1/√2 (kompendiet §3.3.7).

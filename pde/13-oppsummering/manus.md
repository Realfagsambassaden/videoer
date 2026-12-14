# Manus: PDE-er – hele kartet

**Tema: Partielle differensialligninger · undertema: Oppsummering · ca. 2.5 min ferdig film (ca. 242 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.9 Oppsummering)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`. Hele filmen er **kartet** (flytdiagrammet) i stort format: det bygges opp boks for boks mens du snakker, med små ikoner fra de andre filmene i hver boks. Ingen nye formler.

Idé: alle begrepene på ett kart – hva vi har (PDE, type, betingelser), hvordan vi gjør den om til tall (differanser eller volum), og hva vi da må løse (et ligningssystem, eller marsjering i tid – eksplisitt eller implisitt).

---

### 0. Kald start (ca. 5 s)
*Kartet:* hele kartet dempet.

> Alle begrepene om PDE-er, på ett kart. Her henger alt sammen.

**[Du: slå ut med armene mot tavla.]**
*På skjermen:* Alle boksene i kartet blinker kort opp og demper seg igjen (svisj).

### 1. Hva har vi? (0:00–0:35)

> Vi starter med en PDE: en ukjent funksjon av flere variabler. Den har en type: parabolsk, hyperbolsk eller elliptisk – som varme, bølger og Laplace. Typen avgjør hvilke betingelser vi trenger: Elliptiske trenger bare randbetingelser. Parabolske trenger i tillegg én initialbetingelse, og hyperbolske to – både posisjon og fart.

**[Du: tell tre fingre ved typene; ved «to – både posisjon og fart»: to fingre.]**
*På skjermen:* Boksen «PDE» (u(x, t) med to piler ut). Pil til «type»: tre store ord som spretter fram når de sies – «parabolsk», «hyperbolsk», «elliptisk» (grønne) – med eksempelet lite og grått under hvert: «varme», «bølge», «Laplace» (og et lite ikon: varmeflekk, bølge, såpehinne). Pil fra «type» til «betingelser» (oransje «rand» på kantene, turkis «initial» på tidsaksen), og under hver type fylles en liten rad: «elliptisk: rand» · «parabolsk: rand + 1 initial» · «hyperbolsk: rand + 2 initial (u og u_t)».

### 2. Fra PDE til tall (0:35–1:15)

> Så gjør vi den om til tall. Med endelige differanser bytter vi de deriverte med differanser i punkter. Med endelig volum skriver vi bevaringsloven opp for hver celle, så det som går ut av én celle, går inn i neste. To veier – men begge gir én ligning per punkt eller celle.

**[Du: pek til venstre ved «endelige differanser», til høyre ved «endelig volum», hendene sammen ved «begge».]**
*På skjermen:* Kartet deler seg i to grener under «numerisk metode»: «endelige differanser» (tre prikker med sekant) og «endelig volum» (celle med røde flukspiler). Begge grenene renner sammen i én boks: «én ligning per punkt / celle».

### 3. Hva må vi løse? (1:15–2:20)

> Når ingenting endrer seg i tid, får vi et ligningssystem: A ganger U er lik b. Det kan vi løse direkte, eller vi kan løse det iterativt i stedet, ved Jacobi eller Gauss–Seidel.

> I PDE-er som involverer tid, marsjerer vi ett steg om gangen, og regner ut nye verdier for hvert steg. Her skiller vi mellom to typer metoder: Ved *eksplisitt* metode regner vi den nye verdien rett ut av de gamle – raskt, men det krever et lite tidssteg for at løsningen skal være stabil. I *implisitt* metode bruker vi de nye verdiene – da må vi løse et ligningssystem, A U er lik b, i hvert steg, igjen. Tregere per steg, men stabil uansett tidssteg.

**[Du: ved «ligningssystem»: hendene som en firkant (matrise). Ved «Jacobi eller Gauss–Seidel»: en hånd som snurrer (gjentar). Ved «marsjerer»: små skritt med to fingre. Ved «lite nok»: tommel og pekefinger tett sammen.]**
*På skjermen:* Fra «én ligning per punkt / celle» går to piler:
1. «stasjonært» → «A · U = b» (tridiagonal matrise i miniatyr) → to små bokser: «direkte» og «iterativt: Jacobi · Gauss–Seidel» (piler i ring).
2. «tid» → tidsakse med steg (tikk) → to bokser: «eksplisitt: ny fra gamle» med gul lapp «Δt lite nok» og en liten tabell: kolonner «1D» og «2D», rader «varme: r ≤ ½ | r ≤ ¼» og «bølge: r ≤ 1 | r ≤ 1/√2» (vises ved «lite tidssteg»), og under «endelig volum: randcellen strengest» med en liten celle mot en oransje vegg, og «implisitt: ligningssystem hvert steg» med grønn hake «stabil for alle Δt». En liten pil fra «implisitt» tilbake til «A · U = b» (samme løsere).

### 4. Avslutning (2:20–2:35)
*Kartet:* hele kartet lyser.

> Det er hele kartet. Lagre det – og prøv deg på noen oppgaver!

**[Du: pek på kartet; pek ned mot oppgavene.]**
*På skjermen:* Hele kartet lyser opp boks for boks (pling), og står til slutt.

---

**Faglig kontroll:** r ≤ ½ for eksplisitt varmeligning i 1D og r ≤ ¼ i 2D med Δx = Δy (r = diffusivitet · Δt/Δx²), r ≤ 1 for leapfrog i 1D og r ≤ 1/√2 i 2D (r = cΔt/Δx) – som i film 8 og 9 og kompendiet §3.3.6–3.3.7; i endelig volum er grensen at vekten på cellen selv er positiv, strengest i randcellene. Implisitt (bakover Euler) er stabilt for alle Δt. Jacobi og Gauss–Seidel løser A · U = b iterativt (film 7); A er tridiagonal i 1D.

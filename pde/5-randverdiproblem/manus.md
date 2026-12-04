# Manus: Randverdiproblem – fra differensialligning til ligningssystem

**Tema: Partielle differensialligninger · undertema: Endelige differanser · ca. 3–3.5 min ferdig film (ca. 300 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.3.2)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`.

Tre idéer: (1) oppskriften i fire steg (diskretiser · deriverte → differanser · u → U · løs), (2) randverdiene kommer inn i første og siste ligning, (3) hver ligning har bare naboer, så matrisen blir tridiagonal. Eksempel: Dirichlet. (Fiktiv rand, 2D og tid er egne filmer.)

---

### 0. Start (0:00–0:15)
*Kartet:* lyser på «endelige differanser».

> Med endelige differanser kan vi bytte ut deriverte med differanser mellom naboverdier. Nå skal vi bruke det til å faktisk løse en differensialligning.

**[Du: peker på den grønne boksen.]**
*På skjermen:* Tittel «Randverdiproblem» (oransje). Den grønne boksen «u_xx(x_i) ≈ (U_{i+1} − 2U_i + U_{i−1})/h²» med de tre prikkene under.

### 1. Randverdiproblem → ligningssystem (0:15–1:50)
*Kartet:* lyser på «RVP: ligningssystem».

> La oss starte med et randverdiproblem med Dirichlet-betingelser: en differensialligning på et intervall, der vi kjenner svaret i endene – på randen. En strømledning henger mellom to stolper. Utslaget u er null ved begge stolpene: u av null lik u av én lik null. Er ledningen slak og lasten jevnt fordelt, er den andrederiverte, u x x, konstant – la oss si lik to. *HER* er altså randverdiproblemet vi skal løse i dette eksemplet. Den eksakte løsningen finner vi ved å integrere to ganger: u av x er lik x ganger x minus én. Siden vi skal løse numerisk, så bruker vi stor U for å skille eksakt løsning fra vår tilnærmede løsning.

> Oppskriften for den numeriske løsningen har nå fire steg.

> Steg én: diskretiser. Vi deler intervallet i fem like deler, så h blir null komma to. Da får vi to randpunkter, der vi vet svaret, og fire indre punkter, der vi ikke vet hva utslaget U_i er.

> Steg to: I hvert indre punkt bytter vi u x x med differansen for den andrederiverte, altså *denne* formelen. 

> Steg tre: Samtidig bytter vi den eksakte u-en med U – den tilnærmede verdien vi skal finne.

> Da blir differensialligningen til fire helt vanlige ligninger – én for hvert indre punkt. Se på den første: Der dukker U null opp. Men det er randverdien, og den kjenner vi – null. Slik kommer randbetingelsene inn i regnestykket.

> Hver ligning inneholder bare ett punkt og de to naboene. Skriver vi ligningene som en matrise, med en vektor av ukjente, blir det derfor bare tall på diagonalen og rett ved siden av: en tridiagonal matrise. A ganger U er lik b.

> Steg fire: Løs systemet. Og hvis jeg kjapt tar dette i hodet nå så ser vi at... ja tallene blir *sånn* og  – ledningen henger altså ned. 

> I dette tilfellet er den numeriske løsningen faktisk lik den eksakte løsningen. Men det er et spesialtilfelle, fordi løsningen er et andregradspolynom. Generelt vil det være en feil der, som vi må ha kontroll på.

**[Du: viser en hengende ledning med hånda (en bue nedover) mellom to «stolper» (de to pekefingrene). Tell på fingrene ved «steg én», «steg to», «steg tre», «steg fire». Ved «faktisk lik den eksakte»: løftede øyenbryn. Ved «tar dette i hodet»: fingeren mot tinningen, lukk øynene et øyeblikk.]**
*På skjermen:* (lite tekst, store figurer som krymper når noe nytt kommer)
1. To stolper med en ledning som henger mellom dem (kritt). «u_xx = 2» stort, og «u(0) = 0», «u(1) = 0» i oransje ved stolpene.
2. **Fire steg** som en liten sjekkliste øverst til venstre (1 diskretiser · 2 deriverte → differanser · 3 u → U · 4 løs). Det steget vi er på, lyser; de andre er dempet.
3. **Steg 1:** Under ledningen tegnes intervallet [0, 1] og deles i fem (pop × 4): to oransje randpunkter (x₀, x₅) og fire turkise, tomme punkter x₁–x₄. «h = 0.2» mellom to av dem (med piler).
4. **Steg 2 og 3:** Den grønne boksen for u_xx flyr inn, og u-ene i den blir til U-er (u blinker og byttes ut). Så bygges fire ligninger én og én (pop), med vannrett brøkstrek: «(U₀ − 2U₁ + U₂)/h² = 2», «(U₁ − 2U₂ + U₃)/h² = 2», «(U₂ − 2U₃ + U₄)/h² = 2», «(U₃ − 2U₄ + U₅)/h² = 2». I den første og den siste lyser U₀ og U₅ oransje, og blir til «0» (randverdien).
5. Ligningene ganges med h² og stilles opp som A · U = b: matrisen (4 × 4) med −2 på diagonalen og 1 ved siden av, resten tomme ruter; b = (0.08, 0.08, 0.08, 0.08). Lapp: «tridiagonal».
6. **Steg 4:** Løsningen dukker opp i punktene (−0.16, −0.24, −0.24, −0.16), punktene synker ned, og en stiplet parabel x(x − 1) går gjennom alle fire: «eksakt ✓» (pling).

### 2. Avslutning (1:50–2:05)
*Kartet:* lyser på «RVP: ligningssystem».

> Så: Fire steg, og differensialligningen er blitt et ligningssystem som en datamaskin løser på et blunk. Prøv deg på noen oppgaver!

**[Du: fire fingre; pek ned mot oppgavene til slutt.]**
*På skjermen:* De fire stegene med grønne haker (pop × 4), og den hengende ledningen med de fire punktene. Fysikkhjelp-logoen.

---

**Tall (regnet i Python):** u_xx = 2, u(0) = u(1) = 0, fem intervaller, h = 0.2 (h² = 0.04, høyresiden ganget med h²: 0.08): U = −0.16, −0.24, −0.24, −0.16 = x(x − 1) i nodene x = 0.2, 0.4, 0.6, 0.8 (sentraldifferansen er eksakt for andregradspolynomer). En hengende ledning med lite nedheng har u_xx = w/T tilnærmet konstant (vekt per lengde delt på strekket), så formen er en parabel.

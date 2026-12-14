# Manus: Endelig volum – den stasjonære varmeligningen

**Tema: Partielle differensialligninger · undertema: Bevaringslover og endelig volum-metoden i 1D · ca. 4–4.5 min ferdig film (ca. 499 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.5)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.
**Grunnlag:** foilene F23–F24.

**Grafisk språk:** se `pde/LESMEG.md` (kartet, faste farger, formler som bygges). Gangen er alltid fra det generelle til det konkrete.

Tre idéer (bygger på film 10, transportligningen): (1) fra integralformen til staven – ingen strømning, stasjonær, (2) endelig volum skriver den opp for hver celle (koblinger a og kilde S^u), og bevaring blir eksakt, (3) kilder som følger temperaturen (S_P) og randen går inn i den samme ligningen.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «endelig volum».

> Nå skal vi faktisk regne med endelig volum: temperaturen i en stav, med bare fem celler – og svaret blir helt eksakt!

**[Du: hold en penn vannrett foran deg som staven; del den i fem med pekefingeren ved «fem celler». Lur mine ved «helt eksakt».]**
*På skjermen:* En stav, blå i venstre ende og rød i høyre, deles i fem celler (svisj × 4). Tallene 140, 220, 300, 380, 460 dukker opp med «?» over – så en rett linje gjennom dem og «eksakt?!».

### 1. Fra transportligningen til staven (0:00–0:35)
*Kartet:* lyser på «endelig volum → 1D».

> Vi starter med transportligningen, integrert over én celle. Vi ser på varme i en stav som er isolert langs sidene. Det er ingen strømning, og temperaturen har satt seg, så tidsleddet er null. Da står det igjen: Varme inn gjennom veggene, pluss det kilden lager i cellen, er null.

**[Du: pek på formelen på tavla; ved «ingen strømning» og «tidsleddet er null»: stryk ut med en finger i lufta.]**
*På skjermen:* Tittel «Endelig volum: stasjonær varme» (oransje). Den grønne boksen fra film 10 (integralformen) i grått. «u = 0» stryker ut konveksjonsleddet, «stasjonær» stryker ut tidsleddet (rød strek, lyd: «skrap»). «φ = T, Γ = κ». I 1D blir flateintegralet to vegger: «κA (dT/dx)_e − κA (dT/dx)_w + S·ΔV = 0», over leddene: «inn gjennom e», «inn gjennom w», «kilde». En grå celle med røde piler gjennom begge veggene og en gul stjerne.

### 2. Bevaring i hver celle (0:55–2:05)
*Kartet:* lyser på «bevaring i cellen».

> Vi deler staven i celler. Midt i hver celle er det vi kaller en node. Det er punktene hvor vi vil finne temperaturen. Se på én celle, P. Nabocellene i vest og øst kaller vi W og E, og veggene mellom dem w og e. Fluksen gjennom en vegg tilnærmer vi med en rett linje mellom nodene. Fluksen er da ledningsevnen kappa ganger arealet A ganger stigningen: temperaturforskjellen delt på avstanden delta x. Alt foran temperaturforskjellen samler vi i én kobling, a, lik kappa A delt på delta x. Den sier hvor lett varmen slipper over til naboen.
> Varme inn fra vest, pluss varme inn fra øst, pluss det kilden lager i cellen – S u – blir null. Ordner vi det, får vi én ligning per celle: a P T P er lik a W T W pluss a E T E pluss S u. Her er a P summen av koblingene.
> Og naboene bruker samme fluks gjennom veggen de deler, så bevaringen er eksakt – uansett hvor grovt gitteret er.

**[Du: pek på cellene på tavla; vis en pil fra varmt til kaldt med hånda. Ved «samme formel fra begge sider»: før hånda over en tenkt flate og tilbake. Armene opp ved «eksakt».]**
*På skjermen:* Staven deles i fem celler (svisj for hvert snitt), prikker midt i cellene, stiplede flater. Én celle lyser: nodene W, P, E (prikker) og veggene w, e (stiplet, merket). En graf med en rett linje mellom T_P og T_E og stigningen «(T_E − T_P)/δx». Ved «fluksen er da»: «fluks = κA · (T_E − T_P)/δx»; «κA/δx» rammes inn og blir «a» (popp) → «fluks = a (T_E − T_P)». Formelen bygges med «popp»: de deriverte i formelen fra del 1 byttes med stigningene (popp): «κA(T_E − T_P)/δx − κA(T_P − T_W)/δx + S·ΔV = 0» → grønn boks «a_P T_P = a_W T_W + a_E T_E + S^u» med «a = κA/δx», «S^u = S·ΔV» og lappen «a = kobling = κA/δx: hvor lett varmen slipper over»; «a_P = a_W + a_E» og «S^u = det kilden lager» (gul stjerne). Så de fem cellene igjen med like store røde piler over hver flate, som hopper videre: «bevaring: eksakt ✓».

### 3. Randen og kilder (2:05–3:15)
*Kartet:* lyser på «1D (rand og kilder)».

> Noen kilder avhenger av temperaturen selv. Da skriver vi kilden som S u pluss S P ganger T P: en fast del, og en del som følger temperaturen i cellen. Leddet med T P flytter vi over til venstre, så a P blir summen av koblingene minus S P.
> S P må være null eller negativ: et sluk som blir sterkere jo varmere det er. En positiv S P gjør varmt enda varmere – og løsningen kan stikke av.

> Og randen? Der er avstanden fra noden til kanten bare en *halv* celle. Fluksen inn fra randen er da kappa A ganger temperaturforskjellen, delt på delta x over to. Koblingen til randen blir derfor to a. Ganger vi ut, får vi *dette* – akkurat på formen S u pluss S P ganger T P! Så vi klipper koblingen og legger randen inn som en kilde.

> Er det i stedet *fluksen* som er kjent, er den en fast kilde: rett inn i S u. En isolert vegg gir ingenting i det hele tatt.
> Prøv med en stav uten kilder, hundre grader i den ene enden og fem hundre i den andre. Fem celler gir fem ligninger – et ligningssystem med en tridiagonal matrise, akkurat som med endelige differanser. Løser vi det, blir svaret akkurat en rett linje. Det er den eksakte løsningen: Uten kilder er den ekte temperaturen en rett linje, og det var akkurat det vi antok mellom nodene.

**[Du: ved «stikke av»: hånda som skyter oppover. Vis en halv celle med hendene ved «halv vei»; trekk på skuldrene ved «isolert vegg gir ingenting». Til slutt: pek på den rette linja på tavla.]**
*På skjermen:* Den gule stjernen fra scene 2 får to deler: «S = S^u + S_P T_P» (fast · følger T_P). «S_P T_P» flytter seg over til venstre (svisj), og grønn boks: «a_P = a_W + a_E − S_P». «S_P ≤ 0» i gult; en graf som stikker av for S_P > 0 (boing). Så første celle med randen og «δx/2». Grafen fra scene 2: en rett linje fra T_A ved kanten til T_P over avstanden «δx/2». Formelen bygges trinn for trinn (popp): «fluks inn = κA (T_A − T_P) / (δx/2)» → brøken «1/(δx/2)» lyser og skrives om: «= 2/δx» (lite bilde ved siden av: en halv pizzabit som får plass to ganger i en hel – «÷ ½ = · 2») → «= 2 · κA/δx · (T_A − T_P)» (2-tallet flyr fram foran) → «= 2a (T_A − T_P)» (2a lyser). En saks klipper koblingen (lyd: «snipp»); den klipte koblingen får «2a» på seg. «inn fra randen = 2a(T_A − T_P) = 2a·T_A − 2a·T_P» – de to leddene merkes «S^u» og «S_P T_P» (pling). Fire skuffer «a_W», «a_E», «S^u», «S_P» – bidragene flyr ned i riktig skuff med pop: «kjent T_A → S^u += 2a·T_A, S_P −= 2a», «kjent fluks → S^u», «isolert → –», «kilde → S^u + S_P T_P». Så eksempelet: stav med «100 °C» (blå) og «500 °C» (rød), «κA/δx = 100». Ligningssystemet bygges grafisk: de fem cellene står i en rad over et tomt 5 × 5-rutenett. Én celle om gangen lyser; ligningen dens (a_P T_P − a_W T_W − a_E T_E = S^u, med tall) flyr ned og blir én rad (pop): a_P havner på diagonalen, −a_W og −a_E til venstre og høyre for den, S^u i høyresiden b. Randcellene får 300 på diagonalen (100 + 200, «2a» lyser) og S^u = 2.0 · 10⁴ og 1.0 · 10⁵ i b; de indre får 200 og 0. De tomme rutene blir grå nuller. Ferdig: «A · T = b» med båndet langs diagonalen fremhevet og lappen «tridiagonal – som i endelige differanser». Så «løs» (pling): T-vektoren fylles med 140, 220, 300, 380, 460. Cellene farges fra blått til rødt med 140, 220, 300, 380, 460, og en rett linje går gjennom: «= eksakt ✓» (pling). Ved «det vi antok»: den rette linja mellom to noder fra scene 2 lyser kort.

### 4. Avslutning (3:15–3:30)
*Kartet:* lyser på «endelig volum (1D)».

> Én ligning per celle – med randen og kildene i de samme skuffene. Prøv deg på noen oppgaver!

**[Du: åpne armer ved oppsummeringen; pek ned mot oppgavene til slutt.]**
*På skjermen:* Grønn boks «a_P T_P = Σ a_nb T_nb + S^u, a_P = Σ a_nb − S_P» spretter fram (pop), med de fem cellene og pilene fra eksempelet som et lite bilde ved siden av.

---

**Tall (regnet i Python):** κA/δx = 1000 · 0.01/0.1 = 100; randceller a_P = 100 + 200 = 300, S^u = 200 · 100 = 2.0 · 10⁴ og 200 · 500 = 1.0 · 10⁵. Løsning: 140, 220, 300, 380, 460 °C.

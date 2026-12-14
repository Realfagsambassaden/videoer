# Manus: Endelig volum – bevaring i hver celle

**Tema: Partielle differensialligninger · undertema: Bevaringslover og endelig volum-metoden i 1D · ca. 4–4.5 min ferdig film (ca. 492 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.2, §3.4–3.5)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.
**Grunnlag:** foilene F23–F24.

**Grafisk språk:** se `pde/LESMEG.md` (kartet, faste farger, formler som bygges). Gangen er alltid fra det generelle til det konkrete.

Tre idéer: (1) bevaringsloven – endring = inn − ut + produksjon, (2) endelig volum skriver den opp for hver celle, og bevaring blir eksakt, (3) randen og kilder går inn i den samme ligningen.

---

### 0. Kald start (ca. 6 s)
*Kartet:* lyser på «endelig volum».

> Det som går ut av én celle, må gå inn i den neste. Det høres opplagt ut – men det er hele hemmeligheten bak metoden som de nummeriske beregningsprogram for strømning bygger på.

**[Du: hold opp to knyttnever ved siden av hverandre som to celler; «vift» noe fra den ene over i den andre ved «går inn i den neste». Lur mine ved «hele hemmeligheten».]**
*På skjermen:* En rad med fem celler. Røde varmepiler hopper fra celle til celle (pop-pop-pop). «ut av én = inn i neste» spretter inn.

### 1. Bevaringsloven (0:00–0:55)
*Kartet:* lyser på «numerisk metode → endelig volum (fra bevaringsloven)».

> Se på en liten bit av en stav som er isolert. Varmen i biten kan bare endre seg på tre måter: Den strømmer inn på den ene siden, den strømmer ut på den andre, eller den lages inni biten, av en kilde.
> Endring er lik inn minus ut, pluss produksjon. Det er en bevaringslov.
> Lar vi biten bli uendelig liten, blir det en PDE – for eksempel varmeligningen. Men endelig volum-metoden gjør det motsatte: Den lar bitene være *endelige*, og bruker bevaringsloven direkte.

**[Du: vis «en liten bit» mellom tommel og pekefinger; pek inn fra én side og ut på den andre; knipse-gest for «lages inni». Ved «endelige»: hold hendene et lite stykke fra hverandre og la dem stå.]**
*På skjermen:* Tittel «Endelig volum» (oransje). En grå celle med en rød pil inn fra venstre «fluks inn», en rød pil ut til høyre «fluks ut», en gul stjerne inni «kilde S». Grønn boks: «endring = inn − ut + produksjon». En pil ned med «δx → 0» til «ρc T_t = (κT_x)_x + S» (grå), og en pil til siden med «δx endelig» til «endelig volum» (grønn).

### 2. Bevaring i hver celle (0:55–2:05)
*Kartet:* lyser på «bevaring i cellen».

> Vi ser på en stav der temperaturen har satt seg. Da er endringen null: Det som strømmer inn, må strømme ut.
> Vi deler staven i celler. Midt i hver celle er det vi kaller noder. Det er punktene hvor vi vil finne temperaturen. Ser vi på én celle, P, kaller vi henholdsvis vest- og øst-veggen til cella for W og E: Fluksen gjennom en flate tilnærmer vi med en rett linje mellom nodene. Varmen går fra varmt til kaldt, så fluksen er ledningsevnen ganger temperaturforskjellen.
> Samler vi alt, får vi én ligning per celle: a P T P er lik a W T W pluss a E T E pluss S u. a-ene er rett og slett ledningsevner – hvor lett varmen slipper over til naboen.
> Og det fine: Fluksen gjennom en flate regnes ut med samme formel fra begge sider. Det som går ut av én celle, går nøyaktig inn i neste. Bevaringen er eksakt – uansett hvor grovt gitteret er.

**[Du: pek på cellene på tavla; vis en pil fra varmt til kaldt med hånda. Ved «samme formel fra begge sider»: før hånda over en tenkt flate og tilbake. Armene opp ved «eksakt».]**
*På skjermen:* Ved «satt seg»: «endring = 0» (gult), så «inn = ut + … »-vekten balanserer. Staven deles i fem celler (svisj for hvert snitt), prikker midt i cellene, stiplede flater. Én celle lyser: W, P, E og flatene w, e. En graf med en rett linje mellom T_P og T_E og stigningen «(T_E − T_P)/δx». Formelen bygges med «popp»: «κA(T_E − T_P)/δx − κA(T_P − T_W)/δx + S·ΔV = 0» (over de tre leddene: «inn», «ut», «produksjon») → grønn boks «a_P T_P = a_W T_W + a_E T_E + S^u» med «a = κA/δx», «S^u = S·ΔV» og lappen «a = ledningsevne». Så de fem cellene igjen med like store røde piler over hver flate, som hopper videre: «bevaring: eksakt ✓».

### 3. Randen og kilder (2:05–3:15)
*Kartet:* lyser på «1D (rand og kilder)».

> Ved randen er avstanden fra noden til kanten bare en *halv* celle – halv vei, dobbelt så lett for varmen. Ledningsevnen blir dobbel. Vi klipper koblingen til randen og legger den doble ledningsevnen ganger den kjente temperaturen inn i S u, og minus den doble ledningsevnen inn i S P.
> Er det i stedet *fluksen* som er kjent, legger vi den bare inn i S u. En isolert vegg gir ingenting i det hele tatt.
> Og en kilde – for eksempel varme fra strøm – skrives som S u pluss S P ganger T P. S P må være null eller negativ: et sluk som blir sterkere jo varmere det er, og som bremser seg selv. En positiv S P gjør varmt enda varmere – og løsningen kan stikke av.
> Prøv med en stav uten kilder, som er hundre grader i den ene enden og fem hundre i den andre. Fem celler gir hundre og førti, to hundre og tjue, tre hundre, tre hundre og åtti og fire hundre og seksti grader. Akkurat en rett linje – den eksakte løsningen. Uten kilder er den ekte temperaturen nemlig en rett linje, og rette linjer mellom nodene var akkurat det vi antok.

**[Du: vis en halv celle med hendene ved «halv vei»; trekk på skuldrene ved «isolert vegg gir ingenting»; ved «stikke av»: hånda som skyter oppover. Til slutt: pek på den rette linja på tavla.]**
*På skjermen:* Første celle med randen og «δx/2». En saks klipper koblingen (lyd: «snipp»); den klipte koblingen får «2a» på seg. Fire skuffer «a_W», «a_E», «S^u», «S_P» – bidragene flyr ned i riktig skuff med pop: «kjent T_A → S^u += 2a·T_A, S_P −= 2a», «kjent fluks → S^u», «isolert → –», «kilde → S^u + S_P T_P, S_P ≤ 0». Så eksempelet: stav med «100 °C» (blå) og «500 °C» (rød), «κA/δx = 100». Matrisen fylles rad for rad (300, 200, 200, 200, 300 på diagonalen, −100 ved siden av; høyreside 2.0 · 10⁴, 0, 0, 0, 1.0 · 10⁵). Cellene farges fra blått til rødt med 140, 220, 300, 380, 460, og en rett linje går gjennom: «= eksakt ✓» (pling). Ved «det vi antok»: den rette linja mellom to noder fra scene 2 lyser kort.

### 4. Avslutning (3:15–3:30)
*Kartet:* lyser på «endelig volum (1D)».

> Endelig volum: bevaringsloven, skrevet opp for hver celle – én ligning per celle, med randen og kildene i de samme skuffene. Prøv deg på noen oppgaver!

**[Du: åpne armer ved oppsummeringen; pek ned mot oppgavene til slutt.]**
*På skjermen:* Grønn boks «a_P T_P = Σ a_nb T_nb + S^u, a_P = Σ a_nb − S_P» spretter fram (pop), med de fem cellene og pilene fra eksempelet som et lite bilde ved siden av.

---

**Tall (regnet i Python):** κA/δx = 1000 · 0.01/0.1 = 100; randceller a_P = 100 + 200 = 300, S^u = 200 · 100 = 2.0 · 10⁴ og 200 · 500 = 1.0 · 10⁵. Løsning: 140, 220, 300, 380, 460 °C.

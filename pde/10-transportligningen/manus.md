# Manus: Transportligningen og divergensteoremet

**Tema: Partielle differensialligninger · undertema: Bevaringslover og transportligningen · ca. 4.5 min ferdig film (ca. 406 ord tale)**
**Brukes på:** (ingen side ennå – kompendiet IMAx3012 §3.2 og §3.4: «Utledning av transportligningen», «Én ligning – mange fysiske lover», «Integralformen»)
**Format:** du på video foran grønnskjerm nede til høyre, tavla bak. Les sitatblokkene (nesten ordrett er greit); **[Du: …]** er ting du gjør, *På skjermen* er for meg.

**Grafisk språk:** se `pde/LESMEG.md`. Gangen er alltid fra det generelle til det konkrete.

**Rekvisitt:** en pappeske (kontrollvolumet).

Tre idéer: (1) bevaringsloven for en fast boks: endring + ut ved konveksjon = inn ved diffusjon + produksjon – flukser gjennom overflaten, mengder inni (integralform), (2) divergensteoremet: del boksen i småbokser – fluksene mellom dem kansellerer, bare overflaten blir igjen; divergens = det som strømmer ut per volum, (3) to veier: krymp boksen → transportligningen (PDE); endelig volum går baklengs – PDE → flukser gjennom celleveggene. Én ligning gir masse, Navier–Stokes, energi og varme.

---

### 0. Kald start (ca. 8 s)
*Kartet:* lyser på «endelig volum».

> Masse, bevegelsesmengde, energi, varme – nesten all fysikk i strømning følger den samme ligningen. Og ett teorem gjør den om til noe en datamaskin kan regne på.

**[Du: tell fire fingre ved oppramsingen; hold opp én finger ved «den samme ligningen».]**
*På skjermen:* Fire små ikoner spretter fram (pop): en dråpe «masse», en pil med vind «bevegelsesmengde», et lyn «energi», en flamme «varme». De flyr sammen til én grønn boks med «?» (svisj).

### 1. Bevaring for en boks (0:00–1:15)
*Kartet:* lyser på «bevaringslover».

> Se på en boks i rommet – et kontrollvolum – som ligger fast mens væske strømmer gjennom. Vi følger en størrelse, phi, for eksempel energi. Mengden per volum er rho phi.
> Mengden i boksen kan bare endre seg på tre måter. Strømmen kan føre den med seg – det er konveksjon. Den kan spre seg fra der det er mye til der det er lite – det er diffusjon. Eller den kan lages inni boksen, av en kilde.
> Konveksjon og diffusjon skjer gjennom veggene. Fluksen gjennom en liten bit av veggen er fluksvektoren prikket med normalvektoren, som peker ut. Summen over hele overflaten er et flateintegral. Det som er inni boksen, summerer vi med volumintegraler.
> Endring, pluss netto ut ved konveksjon, er lik netto inn ved diffusjon, pluss produksjon. Det er bevaringsloven på integralform.

**[Du: hold esken foran deg ved «en boks». Ved «konveksjon»: før hånda gjennom esken; ved «diffusjon»: spre fingrene utover; ved «lages inni»: knips over esken. Ved «normalvektoren, som peker ut»: pek rett ut fra én side av esken.]**
*På skjermen:*
1. En blå boks «KV» i en strøm av piler (turkis) «u». Inni står «ρφ» (φ = mengde per masse, ρφ per volum).
2. Tre bidrag med pop: turkise piler som går gjennom boksen «konveksjon: ρφ u», røde piler fra mørk til lys flekk «diffusjon: −Γ∇φ (fra mye til lite)», gul stjerne inni «kilde S_φ».
3. Én liten flatebit «dS» på boksen lyser, med n̂ (rød pil ut). «fluks gjennom dS = n̂ · (fluks) dS». Flatebitene legges sammen → «∬_∂KV».
4. Integralformen bygges ledd for ledd, med merkelapper under: «d/dt ∭ ρφ dV» (endring) + «∬ n̂·(ρφ u) dS» (ut ved konveksjon) = «∬ n̂·(Γ∇φ) dS» (inn ved diffusjon) + «∭ S_φ dV» (produksjon). Grønn boks.

### 2. Divergensteoremet (1:15–2:30)
*Kartet:* lyser på «bevaringslover».

> Men en datamaskin vil helst ha noe som gjelder i hvert punkt. Hvordan går vi fra overflaten til punktene inni?
> Del boksen i mange små bokser. Det som strømmer ut av én liten boks, strømmer rett inn i naboen. Legger vi sammen alle småboksene, kansellerer derfor alle de indre veggene. Igjen står bare det som går ut gjennom den ytre overflaten.
> Gjør vi en boks bitteliten, kaller vi det som strømmer ut av den, per volum, for *divergensen* til fluksen. Summen av divergensen over hele volumet er altså lik det som strømmer ut gjennom overflaten. Det er divergensteoremet.

**[Du: ved «del boksen»: hakk med hånda i esken som om du skjærer den opp. Ved «kansellerer»: to hender som skyver like hardt mot hverandre. Ved «divergensen»: knip fingrene sammen til et punkt, og spre dem ut.]**
*På skjermen:*
1. Den blå boksen deles i 3 × 3 småbokser (svisj for hvert snitt). Hver småboks får en rød pil ut gjennom hver vegg.
2. På hver indre vegg møtes to like store piler i motsatt retning og forsvinner parvis (pop-pop-pop, lyd: «puff»). Bare pilene på ytterkanten står igjen og lyser.
3. Én småboks krymper til et punkt; pilene ut fra den: «div F = (det som strømmer ut) / volum» (F = fluksen).
4. Grønn boks: «∭_KV div F dV = ∬_∂KV n̂ · F dS» med «inni: summen av alle små kilder» under venstresiden og «ut gjennom veggen» under høyresiden.

### 3. To veier (2:30–3:50)
*Kartet:* lyser på «PDE ← bevaringslov → endelig volum».

> Nå kan vi gå to veier. Bruker vi teoremet på flateintegralene, står alt under ett volumintegral, og det skal bli null. Det gjelder for *hver eneste* boks, hvor liten den enn er. Da må uttrykket inni integralet være null overalt. Det er transportligningen – en PDE.
> Endelig volum går den andre veien: Vi deler området i celler, integrerer PDE-en over hver celle og bruker teoremet baklengs. Divergensleddene blir flukser gjennom celleveggene. Og fordi naboene bruker samme fluks, er bevaringen eksakt.
> Det fine er at ved å velge phi, diffusjonskoeffisienten gamma og kilden, får vi massebevaring, Navier–Stokes, energiligningen og varmeligningen. Én ligning – og én metode for alle.

**[Du: ved «to veier»: pek til venstre (PDE), så til høyre (endelig volum). Ved «hvor liten den enn er»: klem esken mellom hendene. Ved oppramsingen: tell på fingrene.]**
*På skjermen:*
1. Grønn boks fra del 1. Flateintegralene blir volumintegraler (divergens, lyser): «∭_KV [∂(ρφ)/∂t + div(ρφ u) − div(Γ∇φ) − S_φ] dV = 0». Boksen krymper til et punkt (pling): klammen alene «= 0» → grønn boks «∂(ρφ)/∂t + div(ρφ u) = div(Γ∇φ) + S_φ», lapp «transportligningen».
2. Pil tilbake til høyre: et rutenett av celler; én celle lyser, og div-leddene blir piler gjennom de fire veggene «flukser gjennom celleveggene». To naboceller deler én pil: «samme fluks → bevaring eksakt ✓».
3. Tabell som fylles rad for rad (pop): «φ = 1, Γ = 0 → massebevaring» · «φ = u, Γ = μ → Navier–Stokes» · «φ = i, Γ = k/c_v → energi» · «φ = T, u = 0 → varmeligningen». Ikonene fra kald start flyr inn ved hver rad.

### 4. Avslutning (3:50–4:10)
*Kartet:* lyser på «endelig volum».

> Så: Ved hjelp av divergensteoremet kan vi løse en hel familie av PDE-er numerisk – alle som kommer fra en bevaringslov. Vi deler opp i endelige volum, og krever at bevaringsloven er oppfylt for hvert volum. Det kalles endelig volum-metoden. 

**[Du: ved «dele opp»: hakk med hånda; ved «hvert volum»: pek på cellene på tavla.]**
*På skjermen:* Tre små tegninger spretter fram når de nevnes (pop): småboksene med kansellerte piler («divergensteoremet»), tabellen i miniatyr («en hel familie»), cellene med flukspiler og en hake i hver («bevaring i hvert volum»). Lapp: «endelig volum-metoden» (oransje).

---

**Faglig kontroll:** divF(x) = lim_{V→0} (1/V)∬ n̂·F dS (divergens = netto utstrømning per volum). Integranden må være null når volumintegralet er null for alle kontrollvolumer (forutsatt kontinuerlig integrand). Tabellen følger kompendiet §3.4 (VaM07, kap. 2): masse φ = 1, Γ = 0, S = 0; x-impuls φ = u, Γ = μ, S = −∂p/∂x + S_Mx; energi φ = i, Γ = k/c_v; varme φ = T, u = 0, Γ = κ/c, S/c.

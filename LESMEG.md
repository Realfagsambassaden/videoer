# Videoer – Realfagsambassaden

Manus, tegninger og animasjoner til videoene på fysikkhjelp.no og matematikkhjelp.no. Videoene lages lokalt på Mac med Claude Code. **Instruksen Claude følger står i [`CLAUDE.md`](CLAUDE.md).** Denne fila er oversikten for mennesker.

Ingenting i dette repoet vises direkte på nettsidene. Videoene lastes opp til YouTube og legges inn på sidene i lærebokrepoene av en automatisk nattjobb.

## Slik blir en video til

1. **Manus:** Claude skriver manus ut fra siden/temaet og lærerens tegninger. Læreren redigerer i VS Code til det sitter.
2. **Opptak:** Læreren filmer seg selv foran grønnskjerm, snakker etter manus og bruker rekvisittene. Opptaket ligger på Macen, ikke i git.
3. **Animasjon:** Claude finner pausene i opptaket og lager tavla bak (lærerens tegninger tegnes fram, pluss TikZ/animasjon der det er bedre), i takt med det som sies.
4. **Sammensetting:** Claude fjerner grønnskjermen og legger læreren nede til høyre, oppå tavla, med lyden fra opptaket.
5. **YouTube:** Læreren ser gjennom, ber om justeringer, og laster opp.
6. **Registrering:** Lenken legges inn i `ferdige.yml` for hver side videoen skal vises på. Neste natt bytter nattjobben ut «Video kommer» på sidene med videoen.

## Mapper

```
CLAUDE.md              instruksen til Claude (arbeidsgang, regler, kommandoer, status)
ferdige.yml            register: <side-id> → YouTube-lenke
_verktoy/              verktøyene (lag.js, finn_pauser.py, sett_sammen.py) og fonter, bakgrunn, logo
<tema>/<video>/        én mappe per video, sortert etter tema, f.eks. arbeid-og-energi/potensiell-energi/
```

Videoene sorteres etter **tema** (som på nettstedet), ikke etter lærebok, fordi samme video kan brukes i flere lærebøker, løyper og kurs.

## Redigere manus i VS Code

1. Klon repoet én gang: Cmd+Shift+P → **Git: Clone** → `https://github.com/Realfagsambassaden/videoer`.
2. Hent siste versjon før du begynner (synk-pilene nederst til venstre).
3. Rediger `<tema>/<video>/manus.md`. Cmd+K V gir forhåndsvisning.
4. Lagre, skriv en melding i Source Control, **Commit** og **Sync Changes**.

## Lærerens stil

- **Korte SoMe-videoer (16. desember 2026, Roman-reelen):** speed læreren opp ca. 1.12× (han synes det går treigt ellers). TikTok-versjonen bygges rundt én krok som står på skjermen fra start (her «Finnes det liv på andre planeter?») og runder av med den samme – ikke bare et utdrag. Kvalitet går foran korthet. Læreren trenger ikke være i bildet hele tiden. Morsomme overganger der det passer (læreren flyr ut, spretter inn, solbriller, lyder). Ingen sluttkort med tekst. Hver påstand i manus og tale sjekkes faglig (f.eks. «større leketøy» ble kuttet fordi Webb er større).
- **Lydeffekter i kald start skal stilne før den kalde starten slutter (15. desember 2026 – film 12, utkast 2: alarmen hørtes også etter introen):** hoveddelen tas fra samme lydspor, så en effekt som varer forbi slutten av K-biten spilles en gang til etter introen. Kutt og ton ut effekten minst 0.45 s før slutten. Sjekk alltid den ferdige lyden rett etter introen.
- **Én bevegelse av gangen (15. desember 2026 – læreren: «Film 10–12 er veldig dårlige, for det skjer ALT for mye i samme film»):** det skal aldri skje flere ting samtidig på tavla. Hver bevegelse (et ledd som flytter seg, et symbol som byttes, en pil, en tekst) får sin egen tid, ferdig før neste starter, og står lenge nok til at seeren rekker å følge den. Heller færre ting i en film enn for mange: dropp sidespor, og del heller stoffet i flere filmer. Gjelder både manus (før opptak) og animasjon.
- **HVER bevegelse må forklares eller animeres – ett steg av gangen (15. desember 2026, gjelder alle filmer):** folk greier bare ett steg av gangen. Når et uttrykk blir til et annet, skal det synes hvordan: ledd som forsvinner, poppes vekk etter å ha stått utstrøket et par sekunder; symboler som byttes, flyr gjennom definisjonen (f.eks. Γ gjennom «Γ = κ» og kommer ut som κ, ∯n̂ dS → A ved staven med «A = areal» og pil); tilnærminger skrives mens leddet flytter seg (∭S dV ≈ SΔV); et 0 står der det oppstår og flyr med. Ny ligning lages av den gamle, ikke skrives opp fra ingenting. En ligning man skal bygge videre på, blir stående som referanse (f.eks. over hodet til læreren).
- **Ikke slutt filmen midt i tonefallet:** siste bit skal ende på en avsluttende setning (f.eks. «Prøv deg på en oppgave»), ikke på en setning der stemmen går opp.
- **Omforminger skal animeres, ikke beskrives (14. desember 2026):** når en ligning løses eller stokkes om, flyttes leddene fysisk (ganges/deles over, flyttes over likhetstegnet med fortegnsskift, 2U deles i U + U, parentes kommer på plass), slik at det man løser for, står alene til slutt. Ingen tekstlinje under som forklarer hva som skjer, og ingen egen hjelpelinje ved siden av. Verktøy: `lay()`/`glid()` i `pde/9-leapfrog/anim.mal.html`.
- **Lys opp nøyaktig det som sies (14. desember 2026):** sier læreren «nå», lyser bare leddene ved tid n; «forrige gang» bare n−1; «neste» bare n+1 – ett ord, ett ledd, aldri hele uttrykket. Blinking og bilde må støtte det som sies.
- **Det som er tegnet, skal stå (14. desember 2026):** ikke visk ut noe som nettopp er skrevet, og ikke tegn noe som vises bare et sekund eller to. Trengs det samme på tavla etter en overgang, dropp overgangen (eller krøll bort bare læreren). Aldri visk ut og tegn det samme opp igjen.
- **Samme farge og notasjon hele veien (14. desember 2026):** et ledd får fargen sin første gang det vises og beholder den. Er superskript (tidssteg) brukt, brukes det overalt, også for deriverte: (u_t)ᵢ⁰, (u_xx)ᵢ⁰. Skriv ² som ekte superskript.
- **Tid går loddrett oppover** i rom–tid-figurer (rader n−1, n, n+1 nedenfra og opp).
- **Strenger og figurer skal se fysisk riktige ut:** en strekt streng er en jevn, symmetrisk bue; kraftpiler symmetriske og merket.
- **YouTube-beskrivelser:** aldri < eller > (YouTube avviser vinkelparenteser) – skriv «over»/«under» eller ≤/≥. Gi tittel og beskrivelse i hver sin kodeblokk (kopierbart).

- **Serien heter «Kosmologi med Ben»** (kommer på NRK Skole), ikke «Kosmologi til folket» (8. desember 2026). Gamle promoer med DrNormann og «Kommer på YouTube» klippes om med Ben-logoen.
- **Luft mellom ting (film 5, 3. desember 2026):** Ingenting skal klemmes opp mot kartet øverst eller mot annet innhold. Titler og sjekklister skal ha minst 40 px luft under kartet (y ≥ 150 for en tittel). Det skal se rolig ut, ikke krampaktig.
- **Læreren lenger inn i bildet,** så begge armene synes når han gestikulerer (hoveddel: `midt` ≈ 1450, ikke 1540). Flytt heller tavleinnholdet til venstre enn å dekke det.
- **Tall skrives med siffer:** «4 steg», ikke «fire steg». Stegene i en liste nummereres med sifre i ring.
- **Overgang mellom steg der figuren er den samme:** ikke vask ut og tegn det samme på nytt. Bruk heller et stort stegtall («1», «2» …) som fyller tavla og zoomer ut, med et tungt trommeslag. Figuren blir stående. Vask/krøll bare når det kommer noe helt nytt.
- **Forbindelser tegnes som piler, ikke streker,** og ligningene plasseres så pilene krysser minst mulig annet innhold.
- **En pil skal tydelig starte på det den kommer fra** – rett ved siden av sin egen ligning eller sitt eget ledd, ikke et stykke unna (da ser det ut som den kommer fra noe annet). Må den forbi annet innhold, bøy den rundt (krum pil, `cpil()`), helst inni hverandre så pilene ikke krysser (4. desember 2026).
- **Fargekoden holdes hele filmen:** kontinuerlig u er oransje, diskret U er turkis – også i oppsummeringer og lister (håndskriftfonten skiller nesten ikke u og U).
- **Kutt på enkeltord:** lyden i bitene som kuttes fra ProRes-opptaket på Macen ligger ca. 0.085 s tidligere enn i analysefila (lyd16k). Kuttid = tid funnet i lyd16k + 0.085 s. Sjekk alltid den kuttede bitens lyd med tale-til-tekst før sammensetting (4. desember 2026: «Men» og «oppgaver» ble halve).
- **Læreren står aldri fryst under en overgang** (4. desember 2026): han følger med det gamle bildet når det knørves, sveipes eller svampes vekk, og tones inn (0.35 s) når det nye steget starter (`inn` i plan.json, laget av `lag_plan.py`). Aldri et stillbilde av læreren med lukkede øyne, og bildet av ham skifter aldri før overgangen.
- **Generelt eller spesielt?** (4. desember 2026) Sjekk hver påstand: gjelder den generelt, eller bare for eksempelet (Laplace, u_x = 0, dette rutenettet …)? Sies noe spesielt som om det var generelt, skal det enten sies som spesialtilfelle, eller utvides med en ekstra setning (be læreren spille den inn). Eksempler: gjennomsnittet av naboene gjelder bare Laplace; «Gauss–Seidel dobbelt så rask» gjelder for problemer som dette (ρ_GS = ρ_J²), ikke generelt.
- **Formler som «kommer fra» noe skal utledes på tavla** – vis veien dit (ledd som glir sammen, flyttes over likhetstegnet, deles), ikke bare resultatet. Størrelser («10⁸ tall») vises med hvor de kommer fra (U blir 100·100 lang → A blir 10⁴ × 10⁴).
- **Det som nevnes, lyser opp når det nevnes** («de fire kantene» → kantene lyser).
- **Utregninger vises som ligninger som popper inn i hverandre** (læreren 4. desember 2026): et uttrykk flyr fra der det står inn i plassen det erstatter, det som forsvinner, forsvinner synlig, og resultatet popper inn under – med de samme fargene på de samme størrelsene hele veien (f.eks. fiktivt punkt gult, indre punkter turkis).
- **Overganger i innholdet trenger en overgangssetning:** hopper læreren til noe nytt uten bindeledd, let i opptaket etter en setning som binder sammen («Hva skjer hvis …?», «Men nå …»), eller be om å få den spilt inn. En visuell overgang alene forklarer ikke hoppet.
- **Ikke samme fagord to ganger på rad** («vi legger et fiktivt randpunkt. Et fiktivt randpunkt …») – kutt det ene.
- **Rammer og markeringer skal være motivert:** de kommer når læreren sier det de markerer (f.eks. ett blink på «tridiagonal»), og rammen skal omslutte hele uttrykket (mål bredden, ikke gjett).
- **Spesialtilfeller skal sies som spesialtilfeller** (speilbildet U₋₁ = U₁ gjelder bare når u_x(0) = 0; generelt U₋₁ = U₁ − 2h·u_x(0)).
- **Plott tegnes når de nevnes,** med en lysende tupp mens kurven tegnes, så man ser at den plottes. Det som «hentes inn», kommer inn akkurat når ordet sies (4. desember 2026).
- **Ring rundt noe skal sitte rundt akkurat det** (f.eks. U₀ i ligningen). Sjekk det på stillbilder. Marker «ett punkt med sine to naboer» med det midterste punktet i grønt.
- **Faglig presisjon i manus (4. desember 2026):** u_xx er den andrederiverte, ikke krumningen. Krumningen er u_xx/(1 + u_x²)^(3/2) og er bare omtrent lik u_xx når kurven er slak. Skriv aldri «konstant krumning» om en parabel. Sjekk hver fysisk og matematisk påstand i manus før læreren spiller inn – feil i manus havner i opptaket og kan ikke rettes på tavla.
- **Illustrer det som faktisk sies, riktig:** «utslaget er 0 ved stolpene» → vannrett stiplet linje på u = 0. «Konstant krumning» → et punkt med tangent som glir langs ledningen, mens u_xx = 2 står fast. Tenk gjennom hva illustrasjonen viser før den lages.
- **Lange «tenkepauser» skal være korte og morsomme:** tenkeboblen skal ikke ligge over annet innhold. Tallene raser over skjermen og inn i matrisa, løsningen «U =» kommer med pling, og så går det rett videre.
- **Ting læreren «vinker inn» kommer med en gang,** flyr inn med en komisk lyd og legges der det er ledig plass.
- **Lyd:** Bakgrunnsstøy skal ikke høres. Bruk sterkere støyfjerning og en støyport i pausene (`fx.py`). Knirkelyden er dårlig og skal ikke brukes. **Porten må ikke spise svake lyder i talen** (h-en i «her», -er i «differensialligninger»): terskel ca. −48 dB (`agate=threshold=0.004:range=0.06:attack=2:release=300`), og sjekk ordstarter og -endelser med tale-til-tekst (læreren 7. desember 2026).
- **Automatisk tavlesjekk før levering:** Kjør `node _verktoy/sjekk_tavle.js pde/<film>`. Den finner tekst oppå tekst, streker gjennom tekst, tekst klemt mot kartet og tekst bak læreren, og den skal være grønn før noe leveres.
- **Aldri læreren fra neste bit før en overgang (gjentatt 7. desember 2026 – «Kan du ikke lære deg dette snart?»):** bildet av læreren vises 0.18 s forskjøvet for leppesynk, så uten tiltak viser de siste rutene før hver overgang (og før introen) læreren fra biten *etter* overgangen. `lag_plan.py` setter `maks` (slutten av egen bit) og `komponer.py` holder siste rute. Sjekk alltid stillbilder 0.1–0.3 s før hver overgang: samme klær/stilling som rett før?
- **Les manus og klipp for logikken, ikke ordene (læreren 7. desember 2026):** læreren skal ikke ramse opp det som står på tavla, og ingen setning skal gjenta det forrige sa. Før hver levering: les transkripsjonen som én argumentasjon – følger hvert ledd av det forrige? Er noe sagt to ganger? Starter noe midt i en setning? Henvisninger som «der» må peke på noe som er sagt *og vist* på tavla rett før.
- **Ingen tom tavle før introen:** tavla i kaldstarten står helt til overgangen til introen – ellers ser seeren et glimt av det som kommer etter introen (læreren 7. desember 2026).
- **Kald start og intro (3. desember 2026, gjentatt fra film 3):**
  - Den kalde starten skal si eller vise hva filmen handler om (tittel/tema + en krok). En morsom bit uten tema er ikke nok.
  - Det som var på tavla i den kalde starten, skal være **borte** når hoveddelen begynner etter introen. Det gjelder også det fryste bildet før hoveddelen. Kaldstart-tavla skal være tonet helt ut før KS.
  - Ingen setning skal høres både før og etter introen («Svaret ligger i …» to ganger i film 3).
  - Bare én intro. Det skal ikke dukke opp en ekstra intro midt i filmen.
- **Ingenting fra før en overgang vises etter den** gjelder *alle* overganger: kald start → intro → hoveddel, alle steg i hoveddelen og overgangen til outro.
- **Rare bevegelser og lyder uten tale tas bort** (film 3 og film 4): munnbevegelser, halve lyder, «hmm», at læreren ser ned eller tuller. Fjern også gjentatte ord og fraser («for eksempel» to ganger). Sjekk alle skjøter med tale-til-tekst for doble fraser.
- **La det siste ordet få puste:** minst 0.5 s etter siste ord før et kutt, en overgang eller et klapp. Det gjelder særlig på slutten av scener og av filmen.
- **Ting skal stå lenge nok til at seeren rekker å lese dem**, minst ca. 2 s, før de endres eller forsvinner. Det gjelder også kart og klokke (film 1 og 3).
- **Rammer og bokser skal ligge symmetrisk rundt det de rammer inn.** De skal aldri krasje med teksten, og formelen skal være helt inne i ramma. Sjekk det på stillbilder.
- **Flerlinjede utregninger: likhetstegnene skal stå rett under hverandre.** Det som står likt på to linjer, skal stå på samme sted (film 2, 1:40).
- **Det som står på tavla, skal være faglig riktig og stemme med det som sies** (samme fortegn kan være begge negative; «= 0» bare når det er riktig; en tegning av Neumann skal ikke være Robin). Sjekk hver påstand og hvert tall før levering.
- **Animasjoner av fysikk skal være realistiske:** ingen skarpe knekker på en svingende streng, og en tidsutvikling som ligner virkeligheten.
- **Når en ligning nevnes ved navn** («varmeligningen»), skriv både navnet og hele ligningen. Gi navn mening: «Dirichlet: kjenner u på randen», ikke «u = verdi på randen».
- **Ikke pynt som ikke betyr noe** (en rød ring rundt en prikk, «tada»). Alt på tavla skal bære noe av poenget.
- **Ingen frosne bilder av læreren med rart uttrykk eller blikk** (film 2 og 3). Se på alle stillbilder og frosne bilder før levering.
- **Ikke fysikkhjelp.no-logo i videoene** (2. desember 2026). `#fh` er skjult i alle tavlene.
- **Effekter etter ordet, ikke før** (2. desember 2026): det som illustrerer et ord (f.eks. at «lim» faller når læreren sier «dropper»), skal komme litt *etter* at ordet er sagt – heller et sekund for sent enn for tidlig.
- **Ikke klipp midt i en setning** (læreren, 13. november 2026): overganger (kald start → intro, del → del) og innstramming av pauser legges bare der en setning er ferdig sagt. Sjekk med tale til tekst at siste ord er med før du kutter.
- **Ikke understrek tekst på tavla** (13. november 2026) – bruk farger til å skille og fremheve. Unntak (2. desember 2026): et ord som er *feil* (f.eks. ELENDIGE → ENDELIGE) streks under med rød bølgestrek før det rettes – gjerne ved at bokstavene hopper på plass.
- **Ta bort det som skjer før læreren begynner å snakke** i en bit (f.eks. at han strekker fjæra), med mindre det er selve poenget.
- **Grønnskjermopptakene i PDE-serien (take 3) speilvendes**, så læreren ser mot tavla til venstre (`"speil": true` i `plan.json`). Lyden i .mov fra Macen starter 0.08 s etter bildet – vis opptaket 0.08 s tidligere.
- **Læreren skal mer inn i bildet** (13. november 2026): større og lenger inn mot midten, så begge hendene synes når han gestikulerer – men alltid **bak** teksten på tavla (`"foran": [0, 0, 1920, 1080]` i `plan.json`). Flytt eller krymp læreren heller enn å dekke tekst.
- **Illustrasjoner og formler framfor tekst** (23. november 2026): tegn en klokke for tid og en linjal for rom i stedet for å skrive «tid»/«rom»; vis en formel og et bilde (f.eks. strengen med u(x, 0) = f(x)) i stedet for setninger. Lite tekst på tavla.
- **Farger er faste gjennom hele filmen og bygger opp under historien:** samme ting har samme farge overalt (f.eks. tid/t = 0 i klokkas farge, x i sin egen, hver type/kategori sin farge – hyperbolsk lilla, parabolsk rød, elliptisk gul). Bruk aldri samme farge for to ulike ting (f.eks. rød for både «negativt fortegn» og «parabolsk»). Fortegn skrives nøytralt.
- **Overganger og lyd ved hvert nytt steg i manus** (23. november 2026): svisj-lyd og en tydelig bevegelse (sveip, rotasjon, fly inn/ut) når noe nytt begynner, så seeren merker at historien går videre.
- **Overganger er alltid både lyd og bilde** (23. november 2026): en svisj alene merkes ikke – tavla skal også stryke ut, gli eller sveipe. Et lysende sveip over læreren skjuler at han ser ned i pausen før han begynner å snakke.
- **Lite tekst, bruk tall og piler:** «2. orden» i stedet for «andreordensledd», korte merkelapper med pil til det de beskriver.
- **Navn på et uttrykk («dette er A»):** krøllparentes under uttrykket med pil ned til navnet (`erA()`/`klamme()` i `pde/2-tre-typer/anim.mal.html`). Sett aldri et symbol rett foran eller over en matrise – det ser ut som et produkt eller rot. Gi navnet god plass; flytt heller resten nedover (bestemt 30. november 2026).
- **Vannmerket skal være skarpt:** bruk `_verktoy/ben/ben-neon-skarp.svg` (svak glød, skarp strek), ikke `ben-neon-transparent.svg`, som ser diffus ut i liten størrelse (30. november 2026).
- **Råmateriale til ferdige videoer flyttes til `_to_delete/`** (i samme mappe som videoene, f.eks. `INGENIØRMATTE/_to_delete/<video>/`) så snart læreren har godkjent videoen: råopptaket (`.mov`) og `_arbeidsfiler/<video>`. Læreren sletter mappa selv. Bare det ferdige utkastet og miniatyrbildet blir liggende (bestemt 30. november 2026).
- **Kulhet og overganger framfor tekst (bestemt 1. desember 2026, gjelder fra PDE film 4):** Ikke masse tekst – det visuelle skal bare underbygge det læreren sier. Bruk så store bokstaver og illustrasjoner som mulig, og krymp dem heller når noe nytt skal inn. Satse på kule overganger og fancy/morsomme lyder. Fysiske gags fra læreren (f.eks. et slag mot kameraet) gjøres til effekter (knust kamera/skjerm) – og så går vi rett videre uten forklaring.
- **God lydkvalitet:** støyreduksjon og jevn, ren stemme (høypass, lett kompressor, de-esser ved behov, loudnorm −14 LUFS), lydeffekter i god kvalitet og på riktig nivå under stemmen. Søk på nettet etter teknikker/lyder når det trengs (bestemt 1. desember 2026).
- **Ingen korte innklipp av læreren som stirrer i kamera før en overgang (bestemt 2. desember 2026):** Trengs det pause eller rom før et nytt steg, lag heller en lengre, kul overgang (f.eks. ark som krølles sammen, filmrull som ruller, zoom/glitch) som dekker bildet – ikke et frosset bilde eller et sekund av læreren som bare ser i kamera.
- **Brøker skrives alltid med vannrett brøkstrek** (teller over nevner), aldri med skråstrek «/» på tavla (2. desember 2026).
- **Tekst og formler skal aldri skrives oppå hverandre.** Krymp eller flytt det gamle først (2. desember 2026).
- **Notasjon i numerikk:** liten u_i = eksakt verdi u(x_i); stor U_i = numerisk tilnærming. Bruk små u-er til vi snakker om tilnærmingen (2. desember 2026).
- **Deriverte skrives u_x, u_xx** (indeks), ikke u′ og u″, siden den notasjonen er etablert i PDE-filmene (2. desember 2026).
- **Overganger foran nytt steg skal varieres** (gjelder alle filmer, 2. desember 2026): papirkrølling («knurv»), lysende stripe som sveiper over («sveip», med svosj-lyd) og svamp som vasker tavla («svamp», bilde `_verktoy/svamp.png` fra læreren). Ikke samme overgang hver gang. Overgangen dekker hele bildet (tavle + lærer) og lages på den ferdige komposisjonen: `pde/4-endelige-differanser/klipp/overgang.py` (typen per pause i `OVERGANG` i `edl.py`). **Ingenting fra før overgangen skal vises etter den (læreren, 2. desember 2026 – «håpløst»):** `vis()` i `anim.mal.html` skjuler automatisk alt som startet før siste overgang. Trengs en grunnfigur (kurve, ledning, plate) også i neste steg, tegnes den *på nytt* etter overgangen med `fersk(t0)` (tegnes fram på nytt, ikke bare stående). Sjekk med `node _verktoy/sjekk_overganger.js pde/<film>` (lister elementer som skjules), og med stillbilder 1 og 4 s etter hver overgang. Papirlyden er lærerens eget opptak (`_verktoy/lyd/knurv_ekte_1–3.wav`, fra `INGENIØRMATTE/knørv.mov`); den syntetiske `knurv.wav` brukes ikke. Filmrulla brukes bare til nød.
- **Viskelær på tavla = svamp** (realistisk, `_verktoy/svamp.png`), ikke et tegnet viskelær (2. desember 2026).
- **Lekne feilskrivinger er velkomne:** f.eks. «ELENDIGE DIFFERANSER» som rettes til «ENDELIGE» når læreren sier ordet, med en overrasket Dashman (`_verktoy/dashman/dashman-overrasket.png`) (2. desember 2026).
- **En viktig formel skal få stå alene et par sekunder:** resten viskes ut (viskelær), formelen glir inn til midten og blir større, og forsvinner til slutt med en morsom lyd (boing + pop) (2. desember 2026).
- **Illustrer det som sies, også med bevegelse:** «h blir liten» → punktet glir inn mot x_i; «dropper grensen» → «lim» detter ned og ut (2. desember 2026).
- **Grafer: vis hele funksjonen først** (f.eks. x² på −2 < x < 2), zoom så inn på utsnittet, og zoom mer når sekanter tegnes, så det synes hvilke punkter de går gjennom (punktene tegnes på nytt i sekantens farge) (2. desember 2026).
- **Gag-tempo:** det siste på tavla før slaget kan blåses opp og «treffe» skjermen samtidig med KNOCK OUT (2. desember 2026).
- **Illustrer det som sies, når det sies:** eksempler skrives som «eksempel: x²» med graf i koordinatsystem; skritt som h = 0.1 vises med piler/zoom; sekanter tegnes som rette linjer som fortsetter ut over punktene, gjerne med grafen; resultater sammenlignes synlig med det eksakte svaret (2. desember 2026).
- **Gags må ha tempo:** fysiske gags (slag mot kamera) speedes opp så de føles raske, og får en tydelig tekst/effekt (f.eks. «KNOCK OUT!»). Klipp aldri bort en reaksjon halvveis – ta den med helt eller fjern den helt (2. desember 2026).
- **Speeding: 7 % (1.07) i alle PDE-filmene, også film 4** (Ben prøvde 5 % i film 4, men 7 % var bedre, 2. desember 2026).
- **Blink det læreren peker på i talen** («den ukjente u», «kravet vårt», «lik en konstant»): glød/pop i det ordet sies, gjerne med en morsom lyd (smokk for hver substitusjon, knirk når koordinatsystemet roteres).
- **Kutt bort forklaringer seerne kan stoppe og se selv** (f.eks. hvorfor a/2 – «det kommer to ganger»).
- **Fortegn i samme farge som typen de hører til** (samme fortegn = elliptisk gul, motsatte = hyperbolsk lilla, én null = parabolsk rød), også rutene rundt.
- **Miniatyrbilde:** et undrende blikk passer godt.
- **VIKTIG (24. november 2026): Aldri kutt læreren midt i en setning eller et ord, eller før han har snakket ferdig, og legg inn noen tidels sekunder kunstpause ved hvert nytt tema / lite steg i manus.** Kunstpausen lages med **frosset første bilde** av neste bit (0.6 s, `§` i `edl.py` → `lag_biter.py`), ikke ved å ta med stillheten før han begynner å snakke – der gjør han rare bevegelser med munnen og ser ned. Sjekk også at to tagninger ikke begge blir med («for eksempel» to ganger).
- **Speeding:** PDE-filmene speedes opp ca. 7 % med samme tonehøyde (atempo). Da er overganger og **kunstpauser** enda viktigere: la det være en pause på ca. 0.8 s (etter speeding) ved hvert nytt steg i manus, med svisj og bevegelse på tavla i pausen.
- **Lærerens vitser og morsomme bemerkninger tas med** (f.eks. «dritlett»), gjerne med en latterlyd.
- **Flytt eller krymp læreren mens tavla fylles,** så han aldri står bak tekst, ruter eller formler. Gjerne at han glir litt til side når det kommer nye ting.
- **Vis at to uttrykk handler om det samme (læreren 8. desember 2026):** når en betingelse «settes inn» i en formel (f.eks. u_x(0) = 0 inn i sentraldifferansen), skal formelen som brukes bli stående og verdien fly inn på plassen sin – ikke to løse formler ved siden av hverandre. Seeren har ofte glemt formelen fra før. Generelle resultater skal stå tydelig (ramme, pop), ikke anonymt i grått.
- **Siste ord i hver bit, særlig før outro (film 7, 8. desember 2026: «oppgaver» kuttet – igjen):** Sammenlign tale-til-tekst over hver skjøt *ord for ord* med det læreren sa i råopptaket. Gir ASR et avkortet eller endret ord («oppgave.» for «oppgaver»), er biten kuttet for tidlig. Når neste ord følger uten pause, legg kuttet i overgangen mellom ordene (10 ms-energi), ikke midt i siste stavelse, og ton ut over 40 ms.
- **Forståelse i sentrum – påstander skal vises, ikke bare sies (læreren 14. desember 2026, manus 8):** Sier manuset at noe er «stabilt», «eksakt», «billigere» osv., skal filmen vise *hvorfor* – helst ved å stokke om formelen eller med en grafisk illustrasjon (som vektene i et vektet gjennomsnitt, eller en sagtann som vokser/krymper). Går ikke det, må manuset utvides. Sjekk hvert manus for slike påstander før det sendes til læreren.
- **Illustrasjoner i stedet for tekst (læreren 8. desember 2026, film 7):** Der det går, vis det læreren sier med formler, figurer og endringer på tavla, ikke som setninger. Eksempel: «kildeledd gir et annet uttrykk» → 0 i Laplace-ligningen strekes over og f spretter inn, og telleren i fempunktsformelen får − h²f – ikke en tekstlinje. Tekstlinjer under hverandre (punktlister med hele setninger) er nesten alltid feil.
- **Leppesynk per opptaksfil (film 7, 8. desember 2026):** ulike opptaksfiler kan ha ulik forsinkelse mellom bilde og lyd («Manus 7 slutt.mov» ca. 0.18 s mer enn «Manus 7.mov»). Mål hver fil (munnbevegelse mot lydstyrke: `_verktoy/mal_leppesynk.py`) og bruk egen forskyvning per fil i `plan.json`. Ikke anta at én forskyvning gjelder hele filmen.
- **Ligningene blir stående til de skrives om:** sier læreren «skriver opp dette som et matriseproblem», skal ligningene stå på tavla og masseres over til matriseform der seeren ser dem (ganges med h², ordnes i kolonner, U-ene flyr ut i en vektor) – ikke forsvinne og erstattes av en ny matrise (læreren 7. desember 2026).
- **En pil starter fra midten av sin egen ligning** og går så rett som mulig til målet (læreren 7. desember 2026).
- **Animer omskrivinger:** når en formel skrives om (f.eks. til matriseform), vis det trinn for trinn – «brett ut» og «pakk inn igjen», la ledd fly dit de hører hjemme, og stryk ledd som kansellerer mot hverandre.
- **Tydelig skrift:** ingen svake grå merkelapper; minst ca. 36 px, ligninger større.
- **Ting som er sagt med rekvisitter skal med** – f.eks. når læreren «spiller» på slinkyen som gitarstreng, ta med biten.

Faste ønsker som gjelder alle videoer. Claude fyller på her når læreren sier noe nytt.

- **Kursnøytrale videoer.** En video skal kunne brukes i flere lærebøker, løyper og kurs. Ikke referer til et bestemt kurs, kapittel eller rekkefølge: ikke «i dette kurset/forkurset», «i kapittel 3», «forrige video» eller «neste gang ser vi på …». Det gjelder både manus og tekst på skjermen. Knytt i stedet videoen til temaet (f.eks. «Arbeid og energi · Potensiell energi»). Henvisninger til nettstedet («fysikkhjelp») og til «oppgavene under videoen» er greit.
- **Tavla tegnes alltid på nytt** med TikZ/SVG eller lignende, med uformelle bokstaver i håndskriftfonten. Lærerens tegninger er **bare inspirasjon** for hva som skal stå der. Unntak: Dashman-tegneserien og lignende figurer brukes som de er. Finn gjerne et bedre pedagogisk oppsett ut fra det læreren sier.
- **Ting som beveger seg følger læreren:** når læreren presser sammen eller strekker en fjær, presses/strekkes fjæra på tavla i takt, og kraftvektoren vokser. Vis likevektsposisjonen og hva x er.
- **Merkelappen** øverst til venstre på miniatyrbildet er «Mekanikk» for alt som er kinematikk, dynamikk eller statikk (ikke underområdet).
- **Miniatyrbilder:** bruk gjerne bilder læreren sender (med kolleger, rekvisitter, et tydelig blikk) i stedet for de gamle forsidene. Undertittelen skal være kort og vittig, ikke klisjé («spenning garantert» er for dumt); den kan stå på skrå for et «raskere» bilde, og deles på to linjer hvis den ellers havner oppå den grønne gløden rundt læreren. Titler deles aldri med bindestrek (ett ord = én linje, krympes heller). Er et utklipp skåret av mot kanten av bildet (f.eks. toppen av et hode), legg tittelen over kanten eller ton den ut, så det ikke blir åpenbart.
- **Brøker skrives stablet** (teller over vannrett brøkstrek, f.eks. klassen `.brok` i `anim.mal.html`), ikke ½ eller skråstrek.
- **Vektorer har pil** overalt: F⃗, x⃗, h⃗, dx⃗ i integraler (W = ∫ F⃗ · dx⃗). Rekvisitter tegnes som det de er (boka som bok, ikke sirkel).
- **Forklar formler eksplisitt** – studentene trenger mer enn du tror. Skriv f.eks. «Areal av trekant: A = (1 over 2) · g · h» med en liten trekant før man setter inn x og kx.
- **Lydeffekter i takt med det som skjer i bildet** (sjekk opptaket: «SPJONG» når fjæra faktisk slippes). Gjerne en bølge utover hele tavla ved «SPJONG».
- **Tekst** fra tegningene skrives om med håndskriftfonten Architects Daughter (penere enn håndskrift, men samme preg). Tittelen er oransje.
- **Læreren i bildet:** læreren står foran grønnskjerm og havner nede til høyre. Foreslå gjerne rekvisitter og ting læreren gjør (løfter en ball, trykker sammen en fjær, filmer ute …). Skriv det inn i manus som **[Du:** …**]**, med en liste over rekvisitter øverst.
- **DrNormann-logoen** står øverst til høyre gjennom hele videoen. Fysikkhjelp-logoen bare i starten og slutten.
- **Miniatyrbilde** til hver video, etter malen i lærerens eksempel («ARBEID i fysikken»): stor hvit tittel, grønn lysende undertittel, læreren til høyre med grønn glød, nøkkeltegning og formel, DrNormann-logo. Litt små-spektakulært. Er det et eksperiment i videoen, skal det med.
- **Opptaket kommer først**, og animasjonen tilpasses det læreren faktisk sier og gjør.
- **Lengde:** ca. 3 minutter (ca. 340 ord tale + pauser for det læreren gjør).
- **Notasjon** etter [NOTASJON.md](https://github.com/Realfagsambassaden/Plattform/blob/main/NOTASJON.md): punktum som desimaltegn, naturkonstanter i rett skrift, g = 9.81 m/s², SI-enheter med prefikser, gjeldende siffer.
- **Intro og outro som i Arbeid-videoen, men med grønn DrNormann:** kort DrNormann-intro i negativ der «Dr. Normann» er **neongrønn** (som logoen i hjørnet) → miniatyrbildet som tittelkort → videoen → Dashman-stinger hvis det finnes → outro med den grønne DrNormann-logoen på dempet tavle. Grønn «DrNormann» er lærerens kjennemerke. Intromusikken er alltid den fra Arbeid-videoen v2 (`_verktoy/lyd/intro_musikk.wav`), og outroen får samme musikk litt svakere som tones ut (`outro_musikk.wav`). Lages med `_verktoy/intro_gronn.py` og `_verktoy/outro_gronn.py`.
- **Overganger** gjerne med svisj-lyd og litt leken bevegelse (viskelær over tavla, «SPJONG!», «boing»), slik det er vanlig på YouTube.
- **Morsomme øyeblikk** fra opptaket (f.eks. når læreren rigger opp eller tuller litt) kan klippes inn som en kort kald start før introen. Hold den kort og ta bort teknisk prat (f.eks. «trykke på wireless GoPro og greier»).
- **Avslappet, men kort.** Ta med det beste av det læreren sier, kutt omtak, snubling og lange pauser (også kunstige pauser > ca. 1 s og øyeblikk der læreren bare ser inn i kameraet). Behold pauser der læreren gjør noe med rekvisitter.
- **Små ordkutt og dubbing:** fyllord og nølelyder tas bort («e lik k ganger x» → «lik k ganger x»). Ord kan dubbes inn fra et annet sted i opptaket for å få setningen slik læreren vil («gjør det» → «løfter den»). Kutt aldri starten av et ord («kkurat»); sjekk kuttene med tale-til-tekst.
- **Ingen grønnskjær** i håret eller kantene på læreren.
- **Leppesynk må stemme** (se «Klipping» i CLAUDE.md). Læreren merker det med en gang hvis bildet henger etter.
- **Mapper på Macen:** materialet til en video ligger i iCloud under `Filmprosjekt/DrNormann/<FAG>/<OMRÅDE>/<tema>/`, f.eks. `Filmprosjekt/DrNormann/INGENIØRFYSIKK/MEKANIKK—Ingeniør/Potensiell energi/` (opptaket `MEG.mov`, tegningene som PDF). Den ferdige videoen og miniatyrbildet legges i samme mappe.

- **Ting læreren gjør mot tavla skjer der han ser og har hånda:** stopper han bilen eller den krasjer, skal bilen/muren stå rett ved hånda hans (hånda kan godt være bak muren), og han skal se på Dashman – ikke på sin egen hånd. Her er det greit at tavla går inn i presentatørsonen.
- **Innramming: læreren skal være en tydelig del av filmen.** Heller litt for stor og langt inne enn for liten og ute ved kanten (Kinetisk energi: `hoyde` 760, `midt` ≈ 1470 i `plan.json`). Sjekk at han ikke er skåret av mot høyre kant (særlig når opptaket speilvendes). Kommer han i veien for tekst eller formler, flytt formlene – eller flytt ham bare der det trengs.
- **Læreren bak tegningen:** når læreren ser på noe på tavla (Dashman i bilen etter krasjet), plasser det der blikket hans faktisk lander, og legg tavlestrekene oppå ham (`"foran": [x0, y0, x1, y1]` i `plan.json`, se `komponer.py`).
- **Vis proporsjonalitet i formelen:** «dobbelt så stor masse» skrives som 2 · E_k = ½ · (2m) · v², og «dobbelt så stor fart» som 2² · E_k = ½ · m · (2v)² = 4 · E_k, med tallene farget.
- **Potenser** (v², mv²) løftes litt opp og gjøres litt større enn standardtegnet ² i håndskriftfonten (klassen `.p` i `anim.html`). Også brøken i titler skal være stablet.
- **Utledninger: vis omskrivningene.** Når noe settes inn i en formel (F = m·a, a = dv/dt, dx = v·dt inn i W = ∫F dx), skal uttrykket fly fra der det står og inn på plassen i formelen, som så endrer seg med et «popp» (typene `fly` og `popp` i `kinetisk-energi/anim.html`).
- **Grafer:** skriv navnet på grafen (f.eks. «mv») langs linja, skrått oppover.
- **Morsomme dytt:** når læreren gjør en dytte-bevegelse, kan han gjerne dytte Dashman ut av bildet.
- **Realistisk bevegelse på tavla:** ting som faller skal gå fortere og fortere (y ∝ t², gjerne med «skygger» med like tidsrom), ikke bremse på slutten. Vis heller bevegelsen i løkke flere ganger og la den fryses i sluttilstanden. **Energisøyler følger bevegelsen** hele tiden (også i løkka). Når læreren snakker om et bestemt øyeblikk (kula på toppen), blir tavla stående i det øyeblikket.
- **Synk med rekvisitter:** animasjonen starter når læreren slipper ballen, og fra samme sted (øverst). Spretter en rekvisitt (fjæra) mens han snakker, ta det med i klippet (eller kutt hele sekvensen), aldri halvveis.
- **Læreren står bak illustrasjonene som standard** (`"foran"` over hele tavleområdet i hoveddelen) og **speilvendes** (`"speil": true` i `plan.json`) når han ellers ville sett vekk fra tavla.
- **Samme tegning i flere versjoner** (fjærkanonen før/etter skuddet): like stor, og står på nøyaktig samme sted.
- **Energisøyler med tap:** stiplet linje «startenergi» fra starten, og en stablet «sum»-søyle som viser at summen er like høy hele tiden. Kall den mekaniske energien «E_p + E_k» (eller E_mek), ikke «mek.», og definer mekanisk energi på tavla første gang summen dukker opp.
- **Viktige prinsipper** (energibevaring) kan sprette inn som et grønt stempel.
- **Spesialtegn** som håndskriftfonten mangler (∇) skrives med en reservefont (DejaVu Sans/serif), og vektorpiler med klassen `.v` – sjekk på stillbildet at de vises.
- **Energisøyler:** stiplet linje merket «E_tot» over søylene fra starten av. Kall den mekaniske energien E_mek (= E_k + E_p) når den nevnes i formler.
- **Fargekoding i energiligninger:** potensiell energi turkis (venstre side, mgh), kinetisk oransje (høyre side, ½mv²). Strekene gjennom ting som forkortes skal være tydelige (klassen `.stryk.tykk`).
- **Rottegn** skal ha strek over hele uttrykket (hjelperen `rot()` i `energibevaring/innhold.js`), ikke bare √ foran.
- **Pila for fart** starter i ballens midtpunkt (samme vannrette linje som tyngdepunktet) og vokser med farten.
- **Fjærer i tegninger** tegnes og animeres av Claude (sammenpressing, utskyting), så energien i fjæra blir synlig – ikke lærerens stillestående fjær.
- **Dubbede ord:** bruk hele stavelser med naturlig utklang (ikke kutt midt i en vokal), og fyll hull med romtone, aldri digital stillhet – ellers hører læreren at noe er rart.
- **Oppsummeringen** viser gjerne igjen figurene fra videoen i bevegelse (skateren i rampa, kula i fjærkanonen).
- **Når en video er ferdig:** lagre den som `<video>.mp4` (eller `_ferdig.mp4`) i videomappa på Macen og slett de gamle utkastene. Råopptaket (`Meg*.mov`) kan da også slettes – men bare for videoer Claude har laget.
- **Matematikkfilmer (forelesningsvideoer):** så korte som mulig, pedagogiske og grafiske; én idé per film (høyst tre), og høyst én film per delkapittel i kompendiet (flere delkapitler kan dele film).
- **Det visuelle skal utfylle og forsterke det som sies** (veldig viktig prinsipp): tavla følger det læreren *faktisk* sier i opptaket (han sier nesten, ikke ordrett, det som står i manuset), og viser det som gjør ordene tydeligere – ikke noe annet samtidig.
- **Nok detaljer, men ikke for mye:** ta med det som trengs for å forstå hvorfor, og kutt resten (ekstra varianter, sidespor, «til orientering»).
- **Kort, men HVORFOR – alltid målet med filmene.** **Forklar hvorfor, ikke bare hva:** læreren vil ha den typen forklaring som viser *hvorfor* et kriterium er som det er, med et geometrisk eller intuitivt bilde (f.eks. klassifisering av PDE-er: rotasjon som gjør koeffisientmatrisen diagonal, og informasjon som går i 2, 1 eller 0 retninger). Vis det grafisk med vektorer, rotasjoner og formler som bygges.
- **Fagord i matematikk:** «ordinær differensialligning» (ikke «vanlig differensialligning»).
- **Ordslutter:** kutt aldri slutten av et ord eller en setning («… ganger høyden», «… mv i andre»). Sjekk slutten av hver bit med tale-til-tekst.
- **Repoet på Macen:** læreren har en klone av repoet i `Filmprosjekt/DrNormann/Realfagsambassaden_manus github` og åpner den i VS Code. Lever filer dit med commit + push og så `git pull` i klonen (krever slettetillatelse i mappa for git sine låsefiler) – **kopier aldri filer rett inn i klonen**, det gir konflikter når han trykker på synkroniser.
- **Korte videoer** (TikTok/Instagram/Shorts) har egne manus: enkle «Visste du at …?»- og «Kåffer det?!»-eksperimenter, maks 1 minutt, med DrNormann-logoen og en peker til fysikkhjelp.no. Se «Korte videoer» i CLAUDE.md. Stilen læreren likte («Kopp opp ned», `korte/kopp-opp-ned/`): den mest spektakulære scenen først som krok, plutselige zoom inn/ut og hvite blink med svisj ved kutt, teksting ord for ord, emojier, store stempler («KÅFFER DET?! 🤯», «FAIL 😩»), **bloopers med morsom lyd** (skuffet trombone) og en kort forklaring på hva som gikk galt, forklaringen i fargede bokser, og til slutt svart skjerm med DrNormann-logoen, «Mer fysikk på fysikkhjelp.no» og ut-musikken.

- **TikTok:** kort (helst 15–40 s), krok de første 1–2 sekundene (det mest spektakulære eller et spørsmål), ingen «Ken & Ben»-tekst foreløpig. Læreren vil ha en rekke på 15 snutter før han begynner å legge ut, og senere en rekke med eksamenstips.
- **Treff algoritmene (bestemt 3. desember 2026):** alle korte videoer skal lages for å nå langt: krok i første sekund (tekst + det morsomste bildet), raskt tempo, teksting, under ca. 35 s så folk ser den ferdig, og **et spørsmål folk lett kan svare på** til slutt i videoen (gjerne enten–eller, «Svar under 👇») og i innleggsteksten. Lever alltid innleggstekst med emneknagger.
- **Tekstingen skal alltid synes godt (bestemt 4. desember 2026):** ingenting (rammer, streker, paneler) skal ligge under eller rett ved tekstingen (y ca. 1240–1430 i 1080×1920). Paneler med skjermbilder slutter over y 1225. Skjermopptak med liten tekst skrives heller om til egne store snakkebobler (`korte/eksamenstips/03-bruk-ki/chat.js`), og bildet skal ikke gli sidelengs over tekst.
- **Skift mellom innzoominger i korte videoer (bestemt 7. desember 2026):** veksle mellom vidt bilde og tett innzoomet ansikt (`skala` 1.6–2.0, `y` ca. 0.38) med harde kutt uten svisj (`"svisj": false`). Kutt bare i pauser i talen. Glemmer læreren et ord, kan det klippes inn som en morsom tekst (f.eks. «KONSOLIDERING!» med 💡 og pling).
- **Korte videoer: 15–20 sekunder og sløyfe (bestemt 8. desember 2026, etter TikTok-analysen i `korte/tiktok-analyse.md`):** de fleste seerne falt av etter 1 s, og bare 1.5–5 % så 30 s-videoene ferdig (15 s-snutten: 23 %). Derfor: start rett i handlingen og med spørsmålet/kroken som stor tekst fra første bilde (ingen tittel «EKSAMENSTIPS #N» først), ett poeng, 15–20 s, spørsmålet tidlig, og slutten går sømløst over i starten (sløyfe). Post helst kl. 20–22.
- **Ingen setninger kuttes midt i (bestemt 8. desember 2026)** – heller en litt lengre video enn en halv setning, med mindre det som kommer etter er uviktig. Sjekk hver bit før levering: `python3 korte/_tiktok/sjekk_kutt.py <mappe> …` (tale-til-tekst før, i og etter hver bit i kilden) og `python3 korte/_tiktok/sjekk_ferdig.py <mappe> …` (den ferdige filen bit for bit). Lange klipp deles ikke i del 1/del 2 – læreren synes ikke de er spennende nok til det.

- **Eksamenstips-slutten** (2. desember 2026): ikke fysikkhjelp-outro, men svart kort med hvit «EKSAMENSTIPS», «med», grønn Ben-logo og «@kosmoben» under, maks 2 s, med et par trommeslag fra intromusikken (`"sluttkort": "eksamen"` i `klipp.json`). Ikke la bilder gå uten lyd: vis heller bildene mens stemmen går (voice-over, `"lyd_fra"`).
- **Leppesynk i opptak fra kameraet hans (ProRes .mov, Eksamenstips):** bildet hang ca. 0.2 s etter lyden etter at lydens startforskyvning (0.08 s) var fjernet; legg lyden 0.2 s senere (`adelay=200`).

- **Ingen nettadresse i TikTok-videoene** (2. desember 2026): ikke «fysikkhjelp.no» nederst (`"vis_fh": false` i `klipp.json`); henvisning til nettstedet heller i profilen/bioen.

- **TikTok-forsidebilder** (2. desember 2026): TikTok viser forsiden beskåret til 3:4 i profilen (1080×1440 midt i 1080×1920, y 240–1680). Hold all tekst og logo innenfor y ≈ 300–1600. Mal: `korte/_tiktok/forside.html`, lages med `python3 korte/_tiktok/lag_forside.py korte/<slug>` fra `<slug>/forside.json`.

(Flere faste ønsker for tone, åpning og avslutning noteres her etter hvert.)

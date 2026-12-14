# PDE-videoene (matematikk)

Korte filmer (nå tretten) til PDE-delen (kompendiet IMAx3012, kapittel 3), med **læreren på video** foran grønnskjerm nede til høyre og tavla bak (animert Dashman i hjørnet ble prøvd 12. november 2026, men fungerte ikke godt nok). Hver film har høyst tre idéer. Som hovedregel dekker én film høyst ett delkapittel (noen samler flere), men §3.1 er delt i to filmer (bestemt 12. november 2026): en helt grunnleggende om ODE mot PDE, orden, lineær og homogen, og en om de tre typene. Betingelsene er skilt ut fra «Tre typer» (20. november 2026), og §3.3 er også delt i to (13. november 2026): endelige differanser, og kunsten å løse PDE-er med dem (RVP og marsjering i tid).

| Film | Delkapittel | Idéer |
|---|---|---|
| `1-hva-er-en-pde` | 3.1 Introduksjon til PDE-er | ODE mot PDE: ukjent funksjon av flere variabler · orden og lineær (superposisjon) · homogen eller med kilde |
| `2-tre-typer` | 3.1 Klassifisering | alt ligger i A, rotasjon → tre typer, informasjon i 2/1/0 retninger · kriteriet a² − 4b fra determinanten · kjeglesnittene |
| `3-rand-og-initialbetingelser` | 3.1 Betingelser | uendelig mange løsninger · hvilke og hvor mange (orden teller), velstilt · Dirichlet, Neumann, Robin |
| `4-endelige-differanser` | 3.3 Endelige differanser | numerikk og feil · diskretisering · derivert → differanse (sentraldifferansen er best) |
| `5-randverdiproblem` | 3.3.2 RVP med Dirichlet | fire steg (diskretiser · deriverte → differanser · u → U · løs) · randverdiene i første og siste ligning · tridiagonal matrise |
| `6-fiktiv-rand` | 3.3.4 Neumann: fiktiv rand | én ukjent til · naiv framoverdifferanse ødelegger nøyaktigheten · fiktivt punkt → sentraldifferanse, fortsatt tridiagonal |
| `7-laplace-i-2d` | 3.3.5 (og 3.3.3) RVP i 2D | fempunktsformelen · hvert punkt er gjennomsnittet av naboene · Jacobi og Gauss-Seidel |
| `8-varmeligningen-i-tid` | 3.3.6 Varmeligningen | semi-diskretisering: rom først, så tid · eksplisitt = vektet gjennomsnitt → r ≤ ½ (¼ i 2D) · implisitt |
| `9-leapfrog` | 3.3.7 Leapfrog for bølgeligningen | sentraldifferanse i rom og tid (to tidsnivåer) · oppstart med Taylorpolynom · r ≤ 1 |
| `10-transportligningen` | 3.2, 3.4 Bevaringslover og transportligningen | bevaring for en boks (integralform) · divergensteoremet: indre flukser kansellerer · to veier: PDE og endelig volum, én ligning for alt |
| `11-endelig-volum` | 3.5 EVM i 1D: stasjonær varme | stasjonær: endring = 0 · bevaring i hver celle · kilder og randen |
| `12-endelig-volum-2d-og-tid` | 3.6, 3.7 (og 3.8) EVM i 2D og i tid | fire naboer · eksplisitt tidsskjema · tidssteget ved randen |
| `13-oppsummering` | 3.9 Oppsummering | hele kartet: PDE, type og betingelser · differanser eller volum → én ligning per punkt/celle · ligningssystem (direkte, Jacobi/Gauss–Seidel) eller tid (eksplisitt med Δt-grense, implisitt stabil) |

**Lengde:** alt under 5 minutter er greit (bestemt 12. november 2026). **Anslag:** ferdig film ≈ 0.6 s per ord i sitatblokkene (målt på film 1, 3 og 4: 0.57–0.63 s/ord, med speeding, pauser, overganger, intro og outro). Manuset skal derfor ha høyst ca. 450 ord tale; 300 ord gir ca. 3–3.5 min. (Tidligere anslag i manusene var for lave: «ca. 3 min» ble 5–6 min.) Endelige differanser ble delt i fem filmer (5–9) 2. desember 2026.

**Målet er alltid HVORFOR:** kort, men hver regel og hvert kriterium får en forklaring på hvorfor (vektet gjennomsnitt → r ≤ ½, halv avstand → dobbel ledningsevne, rotasjon → tre typer …).

**Det visuelle skal utfylle og forsterke det som sies.** Læreren leser nesten, men ikke ordrett. Tavla tidsettes og tilpasses etter opptaket (tale til tekst med ordtider): hvert begrep, hver formel og hver animasjon kommer i det øyeblikket det sies, og ingenting på tavla konkurrerer med det som sies akkurat da.

## Grafisk språk (felles for alle filmene)

- **Ingen understreking** – merkelapper skrives i farge uten strek under.
- Viktige symboler (f.eks. u, ∂u/∂t) **lyser opp et øyeblikk** når de nevnes, og får stå lenge nok til at seeren rekker å lese dem før de endres.

- **Egenvektorer og egenverdier holdes adskilt** (læreren, 12. november 2026): egenvektorer er *retninger* og tegnes som piler (like lange, kritt, merket e₁, e₂); egenverdier er *tall* og vises bare som tall (λ₁, λ₂, fortegn som «+ / 0 / −»). Ikke la pilenes lengde eller farge bære egenverdiene.

**Fra det generelle til det konkrete.** Hver film og hver del går samme vei: først idéen i generell form (ord + formel), så en figur som viser hva den betyr, og til slutt et konkret eksempel med tall. Kald start er bare en kort krok; selve forklaringen starter alltid generelt.

**Kartet (flytdiagram).** Øverst til venstre i starten av hver film, og kort mellom delene, vises et lite kart over hele PDE-delen. Boksen vi er i, lyser; resten er dempet. Ved hvert delskifte glir lyset videre (svisj):

```
PDE  ──►  type: varme · bølge · Laplace  ──►  betingelser: initial · rand
  │
  └──►  numerisk metode ──►  endelige differanser ──►  RVP: ligningssystem
                         │                        └──►  tid: eksplisitt · implisitt
                         └──►  endelig volum ──►  bevaring i cellen ──►  1D · 2D · tid
```

**Faste farger** (samme betydning i alle filmene og i formlene):

| Farge | Betyr |
|---|---|
| kritt (hvit) | kjente verdier, tekst |
| turkis `#56d7b8` | ukjente som skal finnes (U_i, T_P), initialbetingelser |
| oransje `#f19c2c` | randen og randbetingelser, titler |
| rød `#e0573d` | fluks / varme som strømmer |
| gul `#eee462` | kilder (S), viktige lapper og advarsler (r ≤ ½) |
| grønn `#6ef04a` | resultatet, bokser med det som skal huskes |

**Formler bygges, de dukker ikke bare opp.** Ledd flyr inn fra figuren der de kommer fra (stigningen fra grafen, fluksen fra pila, randverdien fra veggen) med «popp», ledd som forsvinner strykes over, og den ferdige formelen havner i en grønn boks. Hvert symbol får fargen til begrepet det står for.

**Hvert nytt begrep** (node, flate, fluks, stensil, eksplisitt, implisitt …) dukker opp som en liten merkelapp ved figuren i det øyeblikket det sies, og blir stående litt.

**Opptak:** video foran grønnskjerm (se «Opptak» i `CLAUDE.md`). Les sitatblokkene; **[Du: …]** er det du gjør (peke, gestikulere, rekvisitter). Ta en kort pause mellom avsnittene, og klapp før du tar noe på nytt. Én fil per film. **Lyden:** klypemikrofon tett på (ca. 20 cm fra munnen), opptaksnivå så toppene ligger rundt −12 dB, og et rom med myke flater (lite ekko). Opptaket PDE_1_take2 var svakt (snitt ca. −32 dB) og dumpt (lite diskant), så det måtte forsterkes mye.

(Ikke i bruk nå.) Posituren til Dashman (fra riggen i `Realfagsambassaden/dashman`): `noytral`, `noytral_kopp`, `peker_tavla`, `peker_opp`, `armer_opp`, `tada`, `undrende`, `mystisk`, `lattermild`, `hoho`, `skuldre`, `gruble`, `overrasket`, `skrive`, og ekstra `lyspaere`, `svette`, `spm`, `utrop`.

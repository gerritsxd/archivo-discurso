# Coverage audit, 5-25 October 2026

Run 2026-10-25. Compares the public appearances of the five leaders with `data/items/*.json` (96 items), `data/queue.csv`, `data/queue_backfill.csv` and `m0/inventory.csv`. Fetchable gaps are in `data/missing.csv` (12 rows, 9 appearances).

## Summary

| Person | Known appearances | have | queued | missing | missing with fetchable URL | Coverage (have+queued) |
|---|---|---|---|---|---|---|
| Irene Montero (Podemos) | 9 | 7 | 1 | 1 | 1 | 89% |
| Ada Colau (Frente Amplio) | 19 | 11 | 0 | 8 | 2 | 58% |
| Santiago Abascal (Vox) | 17 | 12 | 0 | 5 | 3 | 71% |
| Pedro Sánchez (PSOE) | 18 | 15 | 0 | 3 | 2 | 83% |
| Alberto Núñez Feijóo (PP) | 20 | 18 | 0 | 2 | 1 | 90% |
| Total | 83 | 63 | 1 | 19 | 9 | 77% |

Coverage is measured against appearances I could see in news coverage, so it is an upper bound (see caveats). One row per appearance, not per recording: an interview cut into three RTVE clips counts once; a rally uploaded on two channels counts once.

## Method

- Moncloa agenda pages (`/presidente/agenda/Paginas/agenda.aspx?d=YYYYMMDD`) and the Moncloa video index for Sánchez.
- One Google News RSS query per person per day (21 days, about 1,100 to 2,000 headlines each), then reading the broadcaster pages behind the headlines (RTVE, laSexta, Antena 3, Onda Cero, SER, Telemadrid, Europa Press, EFE, elDiario.es).
- All followed radio feeds in `m0/feeds.yaml` and `m0/feeds_regional.yaml` scanned for the five names: every interview with a candidate in those feeds is already in `data/items`. Radio is not where the gaps are.
- Party sites: pp.es agenda 404, podemos.info 403. No usable party agenda, so the news lens carries the weight.
- No YouTube request was made. No media was downloaded (HEAD requests only on the 11 media URLs listed).

## Irene Montero (Podemos)

Known appearances 9: have 7, queued 1, missing 1. Estimated coverage 89% of the appearances found.

| Date (Oct) | Appearance | Status | Notes |
|---|---|---|---|
| 10-05 | Interview, SER Hoy por Hoy (Bretos) | have | items |
| 10-05 | Interview, TVE (clip via Podemos YT) | have | items |
| 10-08 | Interview, TVE Mañaneros 360 | MISSING | RTVE Play URL in missing.csv. Feed id 175650 is followed but holds only 20 items, so it rotated out before a run |
| 10-10 | Podemos act, Getafe (speech) | have | items |
| 10-13 | Interview, TVE La hora de La 1 (Intxaurrondo) | have | via RTVE Noticias YT; RTVE Play clip also exists |
| 10-13 | Interview, SER Hoy por Hoy | have | items |
| 10-17 | Consejo Ciudadano Estatal, speech | have | items |
| 10-22 | Video message to Feijóo (Podemos YT) | queued | queue.csv |
| 10-24 | Act with Rufián, Nou Barris | have | elDiario YT item; Montero YT also queued |

## Ada Colau (Frente Amplio)

Known appearances 19: have 11, queued 0, missing 8. Estimated coverage 58% of the appearances found.

| Date (Oct) | Appearance | Status | Notes |
|---|---|---|---|
| 10-05 | Statements to press, Barcelona ("no me postulo") | MISSING | only text (Europa Press); no recording found |
| 10-06 | Statements to press ("me han ofrecido liderar") | MISSING | only text (Europa Press); no recording found |
| 10-08 | Interview, SER Hoy por Hoy | have | items |
| 10-08 | Interview, TVE La hora de La 1 | have | items |
| 10-09 | laSexta Más Vale Tarde | have | items |
| 10-13 | Interview, La 2 / Ràdio 4 Cafè d'idees (Gemma Nierga) | MISSING | no URL found: RTVE feed 131940 only holds the 20 newest and the Colau item is gone |
| 10-14 | Interview, 3Cat Els Matins | have | items |
| 10-14 | Interview, RAC1 El món | have | items |
| 10-14 | Interview, TVE La hora de La 1 ("Compartimos programa") | have | via RTVE Noticias YT |
| 10-15 | Interview, Catalunya Ràdio | have | items |
| 10-15 | Zaragoza: CHA-Frente Amplio presentation, press statements | MISSING | video only on El Periódico de Aragón (WAF 406 blocks fetch); not fetchable |
| 10-17 | Frente Amplio opening rally, Madrid (Manzanares) | have | FA YT + comuns.cat text |
| 10-19 | Statements to press ("dejar de hablar de los partidos") | MISSING | only text (elDiario live blog, Europa Press); no recording found |
| 10-21 | laSexta Al Rojo Vivo | have | items |
| 10-23 | TVE El perro andaluz | have | item dated 10-24 |
| 10-23 | Interview, elDiario.es (Neus Tomàs), video | MISSING | video is elDiario YouTube only; no non-YouTube URL |
| 10-24 | 3Cat Telenotícies | have | items |
| 10-24 | Pensions demo, Madrid: speech and press statements | MISSING | Onda Cero mp3 + laSexta mp4 in missing.csv |
| 10-25 | Sunday statements and act ("llenar las calles") | MISSING | 3 clips in missing.csv (laSexta x2, Europa Press mp4) |

## Santiago Abascal (Vox)

Known appearances 17: have 12, queued 0, missing 5. Estimated coverage 71% of the appearances found.

| Date (Oct) | Appearance | Status | Notes |
|---|---|---|---|
| 10-05 | Interview, Antena 3 Espejo Público | have | items |
| 10-05 | Declaración institucional | have | items |
| 10-07 | Statements ("primero arruina a los españoles...") | MISSING | only text (Europa Press); no recording found |
| 10-11 | Rally, Estepona | have | items |
| 10-12 | Ceuta with Bardella (x2) | have | items |
| 10-14 | Forum Europa with Bardella; "29N ahora o nunca" | have | items (x2) |
| 10-15 | Interview, Telecinco El Programa de Ana Rosa | have | items |
| 10-17 | Statements, Senate pact ("haremos lo necesario") | MISSING | RTVE live only; no recording found |
| 10-18 | Statements, Senate pact (RTVE Informativo 24h) | MISSING | RTVE Play URL in missing.csv |
| 10-18 | Interview, La Razón (video) | MISSING | YouTube embed in article, in missing.csv |
| 10-19 | Declaración institucional | have | items |
| 10-20 | Rally, Ponferrada | have | items |
| 10-21 | A Coruña statement; rally Avilés | have | items (x2) |
| 10-22 | Cuatro Horizonte; Ana Rosa; Burgos statement; rally Segovia | have | items (x4) |
| 10-23 | Rally, Menorca | have | items |
| 10-24 | Rallies, Ibiza and Mallorca | have | items (x2) |
| 10-25 | Sunday statements (Senate, Catalan identity) | MISSING | laSexta mp4 in missing.csv |

## Pedro Sánchez (PSOE)

Known appearances 18: have 15, queued 0, missing 3. Estimated coverage 83% of the appearances found.

| Date (Oct) | Appearance | Status | Notes |
|---|---|---|---|
| 10-05 | Declaración institucional, elections | have | Moncloa + YT |
| 10-06 | Press conference after Consejo de Ministros | have | via RTVE Noticias YT; Moncloa video is in inventory |
| 10-07 | Interview, elDiario.es (Ferraz, Escolar), video; extension 10-08 | MISSING | elDiario YouTube only; no non-YouTube URL |
| 10-09 | PSOE act "Nuestro compromiso es con la gente" | have | items |
| 10-10 | Rally, Dos Hermanas | have | items |
| 10-11 | Rally, Ponferrada | have | items |
| 10-12 | Statements after Fiesta Nacional parade (Ceuta ships) | MISSING | Antena 3 mp4 in missing.csv |
| 10-14 | Rally, Zaragoza | have | items |
| 10-15 | European Council: arrival statements, Mínguez | have | Moncloa + RTVE YT |
| 10-16 | Statement after European Council | have | items |
| 10-17 | Comité Federal / rally, Fuenlabrada | have | items |
| 10-19 | Signing, Estatuto del Estudiantado (Moncloa) | have | items; Short also queued |
| 10-19 | Rally, Valladolid | have | items |
| 10-20 | Oliva (DANA) visit and institutional statement | have | items |
| 10-21 | Rally, Burgos | have | items |
| 10-22 | TVE La Revuelta | have | items (x3) |
| 10-24 | Rally, Granada | have | items |
| 10-24 | Video at Reina Sofía / Guernica | MISSING | Onda Cero mp4 in missing.csv |

## Alberto Núñez Feijóo (PP)

Known appearances 20: have 18, queued 0, missing 2. Estimated coverage 90% of the appearances found.

| Date (Oct) | Appearance | Status | Notes |
|---|---|---|---|
| 10-05 | Declaración institucional; Congreso Empresa Familiar | have | items (x2) |
| 10-07 | Ceuta with Vivas (precampaign start) | have | items |
| 10-08 | Junta Directiva Nacional | have | items |
| 10-10 | Act with Ayuso and Almeida, Madrid | have | items |
| 10-12 | Statements to press after Fiesta Nacional reception | MISSING | Antena 3 / El Mundo text; no clean recording found |
| 10-13 | Act, Huesca | have | items |
| 10-13 | Interview, esRadio Es la Mañana de Federico | have | items |
| 10-14 | Brussels arrival statements (Ceuta ships) | MISSING | Antena 3 mp4 in missing.csv; may be the same event as 10-15 |
| 10-15 | Brussels press statements | have | items |
| 10-16 | Act, Toledo | have | items |
| 10-17 | ONCE Unidad Progresista congress | have | items |
| 10-18 | Act, Barcelona (Albiol) | have | items; 10-19 YT queued (duplicate) |
| 10-19 | Contrato con España presentation | have | items |
| 10-20 | Interview, COPE Herrera | have | items |
| 10-21 | Housing act with Moreno, Seville | have | items |
| 10-23 | Interview, SER Hoy por Hoy | have | items |
| 10-23 | Interview, TVE (TD1, La hora de La 1, Noticias YT) | have | items (x3 recordings, one interview) |
| 10-23 | Rally, Valencia | have | items |
| 10-24 | Act, Vigo | have | items |
| 10-25 | Act with Mañueco, Salamanca | have | items + queue |

## Main gaps

1. **Montero**: nearly complete in what is visible. The one miss is a TVE morning interview (Mañaneros 360, 8 Oct) that rotated out of the 20-item RTVE feed. I found no radio or TV interview of hers after 13 Oct; the next ones (El perro andaluz, Wild Project) are not aired yet.
2. **Colau**: eight appearances missing, five of them with no recording I can reach. Two kinds of gap: (a) short statements to the press (5, 6, 19 Oct) that exist only as text; (b) the 13 Oct Cafè d'idees interview (La 2 / Ràdio 4) and two weekend acts (24 Oct pensions demo, 25 Oct) that only exist as broadcaster news clips. She depends on third-party channels.
3. **Abascal**: weekend statements and the Vox Senate-pact messaging (17 and 18 Oct, 25 Oct) are missing; the Vox channel did not upload them as full events. 7 Oct is a text-only report.
4. **Sánchez**: two print-and-video interviews (elDiario.es 7 Oct, El País 25 Oct, the latter text only) and the 12 Oct post-parade statements. The elDiario.es video exists only on YouTube. Three Moncloa videos (13 Oct Patronato Víctimas del Terrorismo, 19 Oct CENEM, 22 Oct ATRAE) are filtered out as B-roll by `discover_extra.py`; Sánchez may speak in 22 Oct ATRAE, worth a manual look.
5. **Feijóo**: well covered by the PP channel. Missing: 12 Oct press statements and the 14 Oct Brussels arrival (possible duplicate of 15 Oct).

## Sources that keep appearing and we do not follow

| Source | Why it matters | How to follow |
|---|---|---|
| Atresmedia news pages (laSexta, Antena 3, Onda Cero) | Every statement, rally and interview has a 1 to 8 MB mp4 or mp3 clip at `dpvclip.lasexta.com`, `dpvclip.antena3.com`, `dpvclip.ondacero.es`. No DRM, no login, HEAD returns 200. 8 of the 12 missing rows come from here | No RSS found (lasexta/antena3/ondacero rss URLs return 400/404). Discover with Google News RSS (`https://news.google.com/rss/search?q=...`), then read the page for the mp4. **`kind_of()` in `src/fetch.py` returns None for these URLs**; a rule like `"dpvclip." in url and url.endswith(".mp4")` is needed |
| Europa Press video | Longer act footage (19.6 MB for the 25 Oct Colau act) at `video4.europapress.net/ep/H264/.../*.mp4` | Article pages only; same `kind_of` change. RSS `https://www.europapress.es/rss/rss.aspx?ch=66` has just 10 items |
| RTVE Play programmes not in `RTVE_PROGRAMMES` | Candidate statements and interviews appear as clips under these programmes | `https://www.rtve.es/api/programas/<id>/videos.rss` (verified, 20 items each): Informativo 24h 46052, La tarde en 24h 30870, Telediario fin de semana 135932, Los desayunos de TVE 1655, Cafè d'idees 131940 (La 2 / Ràdio 4) |
| RTVE feed depth | All RTVE feeds hold only the 20 newest items; Mañaneros (already followed, id 175650) lost the Montero interview this way | Run `discover_extra.py rtve` at least every 12 h until the campaign ends |
| elDiario.es video interviews | Sánchez (7 Oct) and Colau (23 Oct) long interviews | YouTube channel only; no mp4. Needs the home-PC route, not the VPS |
| La Razón video interviews | Abascal interview 18 Oct | YouTube embed in the article |
| Canal Sur, Telemadrid | Both carry candidate statements. Telemadrid pages already work with the `rtve` kind; Canal Sur serves `static.canalsur.es/.../playlist.m3u8` (HLS, no login) | Telemadrid RSS `https://www.telemadrid.es/rss/section/653010/` (10 items) |
| The Wild Project (Jordi Wild) | Feijóo, Abascal, Colau and Sánchez have all accepted (20 to 24 Oct); episodes land after 25 Oct | Already in `feeds.yaml` (anchor.fm); video is YouTube only |

## Caveats

- The appearance list comes from news coverage. Anything not reported (regional TV and radio interviews, closed events, TikTok/Instagram lives, local acts without press) is invisible here. Real coverage is lower than the table, probably by 10 to 20 points.
- Google News date buckets drift by up to a day; where the same event was reported on two days I matched on content, not date.
- "have" means an item exists for that event from any source, including a clip or re-upload. Where the only recording is a news clip, it is partial.
- I did not verify that every listed clip is the candidate speaking for its whole length. The Colau 25 Oct laSexta and Europa Press clips and the Feijóo 14 Oct clip may overlap other recordings.
- No pp.es, psoe.es, voxespana.es, podemos.info or Frente Amplio agenda was reachable (404 or 403). The Moncloa agenda was, but it lists only 5 days.
- Not fetchable: the Zaragoza video (El Periódico de Aragón, WAF 406), Telecinco/mitele pages (403 and DRM), Atresplayer episodes (paid), Diario Red (403).
- Belarra appears in items and queue but is not one of the five, so she is excluded from the counts.
- Fetch kinds needed for the 12 rows in `data/missing.csv`: `rtve` (2 rows), `direct` (1 row, an m4a served as .mp3), `youtube` (1 row), and a new `direct_video` rule for the 8 mp4 rows (laSexta, Antena 3, Onda Cero, Europa Press hosts).

## 2026-10-26 gap hunt

Run 2026-10-26 (morning), metadata only: no media downloaded, no GPU, nothing in `data/queue.csv`, `data/missing.csv`, `data/items` or `src/` touched. I re-checked every MISSING row above against the archive as it stands now (101 items in `data/items`, 13 in `data/duplicates`/`config/exclude.txt`, the queue files), searched again for the rest, and extended the window to 25-26 Oct. New fetchable rows are in **`data/missing2.csv`** (8 rows, same header as `data/missing.csv`). Every URL passes `kind_of()`: 2 `youtube`, 1 `rtve`, 5 `direct_video`.

### Summary 5-26 Oct

"have" means the appearance is in `data/items`, including items fetched since the first audit. "found" means a new fetchable recording in `data/missing2.csv`. Known counts changed where an earlier row turned out not to be a spoken appearance (see below).

| Person | Known appearances | have | found (missing2.csv) | still missing | Coverage once missing2 is fetched |
|---|---|---|---|---|---|
| Irene Montero (Podemos) | 10 | 8 | 1 | 1 | 90% |
| Ada Colau (Frente Amplio) | 18 | 14 | 2 | 2 | 89% |
| Santiago Abascal (Vox) | 16 | 15 | 0 (+1 probable repeat) | 1 | 94% |
| Pedro Sánchez (PSOE) | 20 | 18 | 1 | 1 | 95% |
| Alberto Núñez Feijóo (PP) | 22 | 19 | 2 | 1 | 95% |
| Total | 86 | 74 | 6 | 6 | 93% |

Not counted above: 26 Oct appearances that had not happened yet when this ran (listed at the end), and one row in missing2.csv that upgrades an appearance we already have (the full Colau act of 25 Oct).

### What changed per earlier MISSING row

| Person | Date | Earlier status | Now | Evidence |
|---|---|---|---|---|
| Montero | 10-08 | MISSING (RTVE Play) | have | item 2026-10-08-montero-70af79 |
| Montero | 10-22 | queued | **still missing** | the only URL is a YouTube Short (`/shorts/2sT0GVC_Fac`), and `fetch.py` skips every `/shorts/` URL, so as things stand it will never be fetched |
| Colau | 10-05 | MISSING | still missing | text only (Europa Press); nothing in the Atresmedia or Europa Press video sitemaps for that day |
| Colau | 10-06 | MISSING | **found** | RTVE Play Cafè d'idees, 6 Oct: the full 3 h programme "Colau, Borràs i Carrizosa..." (she sits on the Tuesday ex-politicians panel). The "me han ofrecido liderar" quote (Europa Press: "reconoció este martes") was most likely said there |
| Colau | 10-13 | MISSING (Cafè d'idees) | **not an appearance** | the 13 Oct Cafè d'idees panel was Borràs, Carrizosa and Gerardo Pisarello (episode slug `laura-borras-carlos-carrizosa-gerardo-pisarello-...`; clip 17263763 is described as a talk with Borràs and Carrizosa). Colau had left the panel after becoming the candidate. Row dropped |
| Colau | 10-15 | MISSING (WAF) | **found** | Europa Press video "Colau: estamos en tiempo de descuento para construir la unidad antifascista" (15 Oct, 21:25), mp4 on video4.europapress.net, HEAD 200 |
| Colau | 10-19 | MISSING | still missing | text only; no clip in either sitemap. The laSexta 10-19 Colau clip is an archive piece about her old 'Supervivienda' stunt, not a statement |
| Colau | 10-23 | MISSING (elDiario YT) | have | item 2026-10-24-colau-2732eb (elDiarioes YouTube, the Neus Tomàs interview) |
| Colau | 10-24, 10-25 | MISSING | have | fetched from missing.csv. The full 25 Oct act (Frente Amplio YouTube, 57 min, Móstoles) is in missing2.csv as an upgrade of the clips |
| Abascal | 10-07 | MISSING | **not a spoken appearance** | Europa Press / Diario de León: the "primero arruina a los españoles" line was a post on X. Row dropped |
| Abascal | 10-17 | MISSING | still missing | RTVE live only; nothing in the Atresmedia or Europa Press sitemaps for 17 Oct; one YouTube search found nothing |
| Abascal | 10-18 | MISSING x2 | have | RTVE clip fetched (same statement as the 10-19 declaración, kept once); La Razón interview is item 2026-10-18-abascal-eb55b7 |
| Abascal | 10-25 | MISSING | have | item 2026-10-25-abascal-4c3eb6 |
| Sánchez | 10-07 | MISSING (elDiario YT) | **found** | elDiarioes YouTube `QmWRiaR2IuM`, 48 min, uploaded 9 Oct ("recibió a elDiario.es a las 12:30 del miércoles en Ferraz"). The laSexta and Antena 3 clips of 9 Oct are cuts of this interview |
| Sánchez | 10-12 | MISSING | have | item 2026-10-12-sanchez-37b6c1 |
| Sánchez | 10-24 | MISSING (Guernica) | have | fetched; kept once together with the Granada rally (overlap 0.91) |
| Sánchez | 10-25 | (El País, text only) | have | item 2026-10-25-sanchez-279c6f (EL PAÍS YouTube) |
| Sánchez | 10-22 ATRAE | lead | not counted | Moncloa page: a 1:44 video with no captions file, described as an "encuentro"; looks like B-roll |
| Feijóo | 10-12 | MISSING | still missing | no clip in the Atresmedia or Europa Press sitemaps; two YouTube searches found only older PP videos |
| Feijóo | 10-14 | MISSING | have | item 2026-10-14-feijoo-a76914 |

### New appearances found (5-25 Oct, not in the first audit)

| Person | Date | Appearance | Source | Evidence the candidate speaks |
|---|---|---|---|---|
| Montero | 10-14 | Statement on the Podemos primaries | Europa Press video mp4 (5.9 MB) | good: the headline is "Irene Montero afirma..." |
| Feijóo | 10-06 | Reaction to the TC amnesty ruling ("castigar en las urnas") | Antena 3 video sitemap, 94 s clip | good: the headline quotes him; may be a social-media video |
| Feijóo | 10-17 | "Coalición de desesperados" on the PSOE-Frente Amplio Senate pact (17:56) | Europa Press video mp4 (19.2 MB) | good; may be a cut of the ONCE event the same day |
| Abascal | 10-13 | "Regularizaciones masivas... asunto europeo" (Madrid, Tuesday) | Europa Press video mp4 (14.2 MB) | good; probably the Forum Europa breakfast already in items (dated the 14th), so not counted as new |

Leads not put in missing2.csv because the evidence is too thin:
- Europa Press 10-21 "EEUU deniega la entrada... Colau sospecha motivos ideológicos" and laSexta 10-21 "Colau denuncia el veto ideológico de Trump". Probably cuts of the 10-21 Al Rojo Vivo interview we already have.
- Europa Press 10-22 "Montero defiende que los ciudadanos puedan escuchar todas las opciones". The speaker could be Irene Montero or María Jesús Montero.

### 25-26 Oct

| Person | Date | Appearance | Status |
|---|---|---|---|
| Feijóo | 10-25 | Act with Mañueco, Salamanca | have |
| Colau | 10-25 | Frente Amplio act, Móstoles | have (clips) + full act in missing2.csv |
| Abascal | 10-25 | Sunday statements (Senate) | have |
| Sánchez | 10-25 | El País interview | have |
| Sánchez | 10-25 | PSOE campaign video, running with Carlos Cuerpo ("¿Cuatro más?") | **still missing**: reported by elDiario.es, but no URL found (probably a party social-media upload or Short); it is a short ad |
| Montero | 10-25 | nothing found | - |
| Sánchez | 10-26 | Rally in Gijón with Adriana Lastra, afternoon (EFE agenda) | not yet happened; PSOE YouTube should carry it (discover.py) |
| Abascal | 10-26 | Presents the Vox candidates, Auditorio de Talavera de la Reina, 19:00 | not yet happened; Vox YouTube |
| Montero | 10-26 | Interview, 'Con Mayor Voz' (OMC Radio), 17:00 | not yet happened; small community station, check tomorrow for a podcast or YouTube upload |
| Feijóo, Colau | 10-26 | no agenda found (EFE / Infobae "Hoy será noticia") | - |
| Sánchez | 11-01 | Salvados (laSexta) interview with Gonzo, announced | future; laSexta clips will show up in the video sitemap |

### Why the remaining 6 can't be reached

- Colau 10-05 and 10-19, Abascal 10-17, Feijóo 10-12: short press statements reported only in text. There is no broadcaster clip in the laSexta, Antena 3, Onda Cero or Europa Press video sitemaps, which together list every clip those outlets published in October. They probably exist only inside TV news bulletins (RTVE, Mediaset) that are not archived as separate clips.
- Montero 10-22: it exists, but as a YouTube Short, which `fetch.py` skips by rule. Gerrit decides whether Shorts that carry a candidate's own message should be allowed.
- Sánchez 10-25 Cuerpo video: no URL found.

### Method and limits of this pass

- **Atresmedia video sitemaps** (allowed by robots.txt): `https://www.lasexta.com/sitemaps/video_2026_10.xml`, `https://www.antena3.com/noticias/sitemaps/video_2026_10.xml` and `https://www.ondacero.es/sitemaps/video_2026_10.xml` (index: `.../video_sitemap_index.xml`). Each entry has a title, description, tags, duration, publication date and `video:content_loc`, which is the `dpvclip.*` mp4 that `fetch.py` already downloads. In October, 355 entries name one of the five; most are commentary, so they need a title rule (candidate name followed by a verb or a colon, as in `discover_extra.py`).
- **Europa Press**: the daily sitemaps `https://www.europapress.es/sitemap_diario/YYYY-MM-DD/` list every article and `/videos/` page of the day, and `https://www.europapress.es/sitemap_videos.xml` covers the last ~4 days with a `content_loc` mp4. A video page's mp4 follows `https://video4.europapress.net/ep/H264/<YYYYMMDD>/<14-digit id from the page URL>.mp4` (checked by HEAD on 6 ids from 13-26 Oct). Article pages go behind a CAPTCHA (transparentedge) after about ten requests in a row; the sitemaps and the mp4 host did not.
- **RTVE**: robots.txt (`/akamai/robots.txt`) disallows `/api/`, `*.json` and `*.xml`, which includes RTVE's own sitemaps. Only `.rss` and HTML pages are allowed. The programme page modules `https://www.rtve.es/play/videos/modulos/capitulos/<programme id>/` and `.../modulos/clips/<id>/` are plain HTML and go back further than the 20-item RSS (Cafè d'idees: back to 30 Sep).
- **elDiario.es** embeds Dailymotion, not YouTube, in its articles. `kind_of()` returns None for Dailymotion, and Dailymotion's robots.txt disallows `/player/metadata/video/` (what yt-dlp uses) and all of `api.dailymotion.com`. Fetch the YouTube copy on the elDiarioes channel instead.
- **radioteca.cat** indexes the Cafè d'idees audio, but its robots.txt disallows ClaudeBot, so I didn't use it.
- YouTube: 15 metadata requests in total (searches with `--flat-playlist` plus single-video metadata, 12 s apart; no channel listing).
- The web search tools index little of October 2026; most finds came from the sitemaps.

## 2026-11-10 gap hunt (27 Oct - 9 Nov)

Run 2026-11-10, metadata only: no media downloaded (HEAD requests on the candidate files), no yt-dlp, no request to youtube.com, no GPU, nothing in `src/` run, no file touched except this section and **`data/missing3.csv`** (20 rows, header of `data/missing2.csv`). Compared against `data/items` (195 files, the newest dated 29 Oct), `data/queue.csv` (190 rows), `data/queue_backfill.csv`, `data/manual.csv`, `data/missing.csv`, `data/missing2.csv`, `config/exclude.txt` and `config/known_gaps.json`, matching on person + date + event. Every URL in missing3.csv passes `kind_of()` as written in `src/fetch.py` (read, not run): 12 `direct_video`, 4 `direct`, 3 `youtube`, 1 `rtve`.

### Summary 27 Oct - 9 Nov

One row per appearance, not per recording. "In archive or queue" means an item or a queue row exists for that event from any source, including a clip. "Missing with URL" is a new recording in missing3.csv. "Unreachable" means the appearance is reported but I found no recording I can fetch.

| Person | Known appearances | In archive or queue | Missing with URL (missing3.csv) | Unreachable |
|---|---|---|---|---|
| Pedro Sánchez (PSOE) | 15 | 12 | 3 | 0 |
| Alberto Núñez Feijóo (PP) | 19 | 10 | 4 | 5 |
| Santiago Abascal (Vox) | 18 | 16 | 2 (1 of them a possible duplicate) | 0 |
| Ada Colau (Frente Amplio) | 13 | 9 | 3 | 1 |
| Irene Montero (Podemos) | 11 | 4 | 6 | 1 |
| Total | 76 | 51 | 18 | 7 |

missing3.csv has 20 rows: the 18 above plus 2 upgrades of Colau appearances that are queued only as party clips (the full Fórum Europa breakfast of 5 Nov and RTVE's own cut of 'Al cielo con ella' of 8 Nov). The counts are what I could see; they are not coverage of everything that happened (see limits). Most of the 51 are queue rows that have not been fetched yet: `data/items` stops at 29 Oct.

### Pedro Sánchez (PSOE)

| Date | Appearance | Status | Notes |
|---|---|---|---|
| 10-28 | Interview, podcast 'Keep It Cutre' (published 07:00, recorded before the accident) | MISSING, found | 69.8 min, megaphone mp3 in missing3.csv. The queue only has a 0.7 min TVE clip quoting it |
| 10-28 | Statement from the Urda command post | have | items (El Mundo YT 32 min) + queue |
| 10-29 | Press appearance after the CECOPI meeting, Toledo | have | items (Moncloa YT) + Moncloa video queued |
| 10-30 | Appearance in Madrid ("confianza quebrada") | queue | Moncloa YT, RTVE clips |
| 11-02 | World in Progress forum, Barcelona | queue | Moncloa YT + Moncloa video + El País YT |
| 11-04 | Declaración institucional after Puente's resignation (Cuerpo to Transportes) | queue | Moncloa YT + Moncloa video |
| 11-04 | Opening of the XXX Cumbre Iberoamericana | queue | Moncloa + ABC YT |
| 11-04 | Closing of the XVI Encuentro Empresarial Iberoamericano | queue | Moncloa + ABC YT |
| 11-05 | Plenary speech, Cumbre Iberoamericana | queue | Moncloa video + El Mundo / El País YT |
| 11-05 | Closing press conference with Allamand and Asfura (Milei, Koldo answers) | queue | Moncloa YT, ABC YT, laSexta YT, TD2 clip |
| 11-06 | Rally, Valencia (with Bernabé and Morant) | queue | PSOE YT + elDiario live |
| 11-07 | Rally, Tarragona (with Illa) | queue | PSOE YT, elDiario live, 3Cat |
| 11-08 | Rally, Bilbao (with Patxi López) | queue | PSOE YT + elDiario live |
| 11-08 | Interview, podcast 'Memorias de Pez' (Borja Fernández) | MISSING, found | 77.4 min, megaphone mp3 in missing3.csv |
| 11-09 | Interview, La Séptima (Javier Ruiz), evening | MISSING, found (not verified) | YouTube URL from a search result; channel, date and length not checked |

Not counted: 31 Oct meeting at the emergencies centre (15 s B-roll); the 5 Nov Zelenski meeting video (queued, no sign he speaks to camera); the 9 Nov message on labour rights (Antena 3 has an 18 s clip, Europa Press reports the words, I could not tell if it is a video or a text post); the goodbye to Wyoming on El Intermedio on 5 Nov (quoted, looks like a written message); the Salvados interview announced for 1 Nov, which was not broadcast (laSexta, 8 Nov: Gonzo calls it the "entrevista frustrada").

### Alberto Núñez Feijóo (PP)

| Date | Appearance | Status | Notes |
|---|---|---|---|
| 10-27 | Interview, Onda Cero Más de uno (Latorre) | MISSING, found | 41.6 min mp4 in missing3.csv. The queue has the tertulia about the interview, not the interview |
| 10-27 | Presentation of the Madrid list | have | items (PP YT 96 min) |
| 10-28 | Statement after the rail accident | have | items |
| 10-29 | Press statements at the Urda command post | have | items |
| 10-30 | Statement after meeting rail experts | queue | PP YT, El País, elDiario, RTVE |
| 11-01 | Interview, La Vanguardia (Sunday) | unreachable | print interview; no recording found |
| 11-02 | Interview, Telecinco (morning; "fuga de indignados a Vox") | unreachable | Mediaset pages return 403; no copy found elsewhere |
| 11-02 | Speech to the Comité Ejecutivo Nacional | queue | PP YT + RTVE clip |
| 11-03 | Europa Press breakfast | queue | PP YT + ABC live |
| 11-03 | Interview, laSexta Al Rojo Vivo | MISSING, found | 33.7 min mp4 in missing3.csv |
| 11-04 | Interview, Antena 3 Espejo Público (Griso) | MISSING, found | 37.7 min mp4 in missing3.csv |
| 11-04 | 'La Razón de...' (Marhuenda), evening | queue | PP YT; the Antena 3 Noticias YT row dated 11-06 is probably a cut of it |
| 11-05 or 11-06 | Interview, El Chiringuito (World Cup 2030 final) | unreachable | reported by Telecinco on 6 Nov; the programme is on Mediaset (403); air date not verified |
| 11-07 | Rally, Valladolid | queue | PP YT + ABC live |
| 11-08 | Act with Juanma Moreno, Málaga | queue | PP YT + elDiario live |
| 11-08 | Interview, El País (Sunday) | unreachable | print interview; I could not check for a video (elpais.com is closed to the search tool, no YouTube request made) |
| 11-09 | Interview, Cuatro 'En boca de todos' | unreachable | Mediaset (403); no copy found elsewhere |
| 11-09 | Act in Palma (Pueblo Español) | queue | PP YT, El País, El Mundo live |
| 11-09 | Pledge video published on X | MISSING, found | 2.6 min, Antena 3 mp4 in missing3.csv; a campaign video, low priority |

Not counted: the 5 Nov meeting with María Corina Machado (no statement recording reported).

### Santiago Abascal (Vox)

| Date | Appearance | Status | Notes |
|---|---|---|---|
| 10-27 | Statement to the media, Plasencia | have | items |
| 10-27 | Interview, Telemadrid | have | items |
| 10-27 | Rally, Zamora (plaza de La Marina), evening | MISSING, found (possible duplicate) | no queue row names Zamora. The Vox upload of 29 Oct "No nos callaremos jamás" may be it; not checked. Europa Press cut in missing3.csv |
| 10-28 | Interview, Antena 3 Espejo Público (as the accident broke) | MISSING, found | 5.5 min cut in missing3.csv; the whole interview is on atresplayer only |
| 10-28 | Statement to the media, Santander | have | items |
| 10-28 | Rally, Valladolid, evening | queue | ABC live 10-28; Vox clip "en VALLADOLID" queued 11-01 |
| 10-29 | Rally, Ávila | queue | elDiario clip 10-29; Vox uploads of 29 and 31 Oct. Which upload is Ávila is not verified |
| 10-31 / 11-01 | Interview, El Mundo (video) | queue | El Mundo YT |
| 11-03 | Interview, Telecinco El Programa de Ana Rosa | queue | Vox YT |
| 11-03 / 11-04 | Statement to the media, Albacete | queue | Vox YT; exact day not verified |
| 11-03 / 11-04 | Statement to the media and act, Ciudad Real | queue | Vox YT (statement + clip of the act) |
| 11-04 | Interview, Onda Cero Más de uno (Latorre) | queue | Onda Cero mp3 + Vox YT. See the note on triton-vod URLs below |
| 11-04 | Act, Cuenca (Plaza Mayor) | queue | Vox YT |
| 11-05 | Act and statements, Teruel | queue | Vox YT, Europa Press YT |
| 11-06 | Act, Granada | queue | Vox YT |
| 11-07 | Act, Guadalajara (Auditorio Pedro Díaz) | queue | Vox YT |
| 11-08 | Act, Girona | queue | Vox YT |
| 11-09 | TVE La Revuelta | queue | 2 RTVE clips; the whole programme is rtve.es/play/videos/la-revuelta/programa-09-11-26-santiago-abascal/17306884/ |

Not counted: posts on X (31 Oct, 2 Nov, 3 Nov, 7 Nov), the meetings with Kast (2 Nov) and Milei (4 Nov), and the Vox uploads for Madrid and Huesca found on 9 Nov, which I could not date inside the window.

### Ada Colau (Frente Amplio)

| Date | Appearance | Status | Notes |
|---|---|---|---|
| 10-28 | Interview, SER Hoy por Hoy | queue | SER mp3, 24.9 min |
| 10-28 | Housing speech (Frente Amplio YT, 24.6 min) | have | items |
| 10-29 | Video on social media about the accident | unreachable | Europa Press: "un vídeo publicado en las redes sociales"; no URL found |
| 10-30 | Statements to the media, Barcelona (asks Puente to resign) | MISSING, found | Europa Press mp4 (75.8 MB) in missing3.csv |
| 11-02 | laSexta Al Rojo Vivo | queue | Frente Amplio YT; laSexta also has a 10.8 min mp4 |
| 11-03 | Interview, Onda Cero Más de uno (Latorre) | MISSING, found | 29.2 min mp4 in missing3.csv. The queue has the tertulia, not the interview |
| 11-03 | SER Hora 25, evening | MISSING, found | 4.2 min mp3 in missing3.csv |
| 11-03 | TVE La noche en 24h | queue | RTVE clip |
| 11-04 | TVE La hora de La 1 | queue | RTVE clip + Frente Amplio YT |
| 11-05 | Fórum Europa breakfast, Madrid (wealth tax) | queue (clip) | full recording in missing3.csv as an upgrade (YouTube id from the organiser's page) |
| 11-06 | Frente Amplio video "Vamos a expropiar a fondos..." | queue | event not identified |
| 11-07 | Rally, Barcelona (with Urtasun and Delgado) | queue | elDiario live; TVE clip 11-08 |
| 11-08 | TVE Al cielo con ella | queue (clip) | RTVE's 15.5 min cut in missing3.csv as an upgrade |

### Irene Montero (Podemos)

| Date | Appearance | Status | Notes |
|---|---|---|---|
| 10-27 | TVE La Revuelta, with Rufián | have | items (67.8 min + clips) |
| 10-29 | Videos on social media about the accident | unreachable | Europa Press: "un vídeo posterior publicado en sus redes sociales"; no URL found |
| 11-02 | Statements after meeting the CGT rail section | MISSING, found | Europa Press mp4 (82.0 MB) in missing3.csv |
| 11-03 | Statements in A Coruña after meeting Inditex workers | MISSING, found | Europa Press mp4 in missing3.csv, 3 more cuts in the notes |
| 11-03 | SER Hora 25, evening | MISSING, found | 5.2 min mp3 in missing3.csv |
| 11-04 | Presentation of her candidacy | queue | Podemos YT |
| 11-05 | Statement on the minimum wage | MISSING, found (setting not verified) | Europa Press mp4 in missing3.csv |
| 11-06 | Europa Press breakfast, Madrid | MISSING, found | Europa Press YT URL from a search result (not opened); 7 Europa Press cuts listed as fallback |
| 11-07 | Act in Madrid with Rufián | queue | Podemos YT, Irene Montero YT, elDiario live |
| 11-08 | Statements after the Sindicato de Estudiantes congress | MISSING, found | Europa Press mp4 in missing3.csv |
| 11-09 | Interview, RNE | queue | Podemos YT clip |

The 28 Oct Cafè d'idees item filed under Montero is a panel talking about her, not an appearance.

### Unreachable (7) and why

| Person | Date | Appearance | Reason |
|---|---|---|---|
| Feijóo | 11-01 | La Vanguardia interview | text only; no recording found |
| Feijóo | 11-02 | Telecinco interview | Mediaset: telecinco.es and cuatro.com answer 403 to this machine and full programmes are on mitele (DRM); no cut on other broadcasters' sitemaps |
| Feijóo | 11-05/06 | El Chiringuito interview | Mediaset, same reason; date not verified |
| Feijóo | 11-08 | El País interview | text; a video may exist on the El País YouTube channel, not checked |
| Feijóo | 11-09 | Cuatro 'En boca de todos' interview | Mediaset, same reason. A Cuatro headline exists ("Jamás un miembro del PP le ha ofrecido dinero al señor Koldo García") but the page is not readable from here |
| Colau | 10-29 | Social-media video on the accident | published on social networks only; no URL found, and X needs a login |
| Montero | 10-29 | Social-media videos on the accident | same |

The three Mediaset interviews are the largest hole: each is a full interview with a candidate. The PP usually re-uploads its leader's interviews to its YouTube channel, which I did not look at. One YouTube search per interview, once the download job is done, would settle it.

### Leads not put in missing3.csv

- Two YouTube results I could not date or attribute: "Entrevista a IRENE MONTERO: 'Necesitamos una izquierda fuerte, si no, la derecha manda sin gobernar'" (`UQaiJKEDqgg`) and "Entrevista exclusiva a Alberto Núñez Feijóo" (`gV8FlpMbi4w`). Titles from a web search only.
- Abascal on Onda Cero, 4 Nov: the full interview also exists as `https://dpvclip.ondacero.es/assets17/2026/11/04/AFB50E64-4E09-4D7C-B9A2-0F5FD6491102/640x360.mp4` (33 min). Not added because the appearance is queued twice, but see the next section.
- Sánchez, 9 Nov, labour-rights message: `https://dpvclip.antena3.com/assets3/2026/11/09/94DFA38A-627D-41DC-8473-E139911F2E96/640x360.mp4` (18 s). Not clear that his voice is in it.

### Pipeline findings from this pass

- **Onda Cero feed rows cannot be fetched as written.** The Más de uno / La Brújula feed gives URLs of the form `https://triton-vod.ondacero.es/?programa=...&origen=/mp_audios4/.../<id>.mp3&...`. `kind_of()` strips the query string before testing the extension, so it returns None for them. `data/queue.csv` has 6 such rows and `data/items` has 0 items with a triton-vod URL. Read from the code, not tested by running it. The HEAD on these URLs redirects to a plain mp3 (200), so a rule on `origen=` ending in `.mp3` would be enough.
- **The Onda Cero interviews themselves were skipped by discovery.** For Feijóo (27 Oct) and Colau (3 Nov) the feed held both the interview episode and the tertulia about it; only the tertulia reached the queue. The Abascal interview (4 Nov) did reach it. I did not find out why.
- **Podcasts outside `m0/feeds.yaml` carried two of the longest interviews of the period** (Keep It Cutre, Memorias de Pez: 147 minutes of Sánchez together). Both have open RSS feeds with mp3 enclosures.
- **Europa Press cuts are the only recordings of Montero's daily statements.** Five of her six missing appearances exist only there (plus the breakfast on its YouTube channel). The Podemos channel did not publish them, as far as the queue shows.

### Method and limits of this pass

- **Atresmedia video sitemaps** for October and November (`lasexta.com/sitemaps/video_2026_MM.xml`, `antena3.com/noticias/sitemaps/...`, `antena3.com/sitemaps/...` for programmes, `ondacero.es/sitemaps/...`): 166 entries in the window name one of the five in the title (that count includes a few from the Europa Press video sitemap, which only covers the last two days); I read all the titles and opened 9 pages to establish the setting.
- **Europa Press daily sitemaps** `sitemap_diario/YYYY-MM-DD/` for all 14 days: 129 `/videos/` pages whose slug contains one of the five surnames (other people included) and 194 article URLs whose slug starts with one ("montero" in the Andalucía section is María Jesús Montero and was left out). I read 37 article pages (52 requests, 12 s apart) to find where each statement was made; no CAPTCHA appeared. The mp4 of each video page was checked by HEAD (22 files, all 200).
- **All 44 feeds in `m0/feeds.yaml` and `m0/feeds_regional.yaml`**, scanned for the five names in episode titles inside the window.
- **RTVE** programme modules (`/play/videos/modulos/clips/<id>/` and `/capitulos/<id>/`, plain HTML) for 13 programmes, including Al cielo con ella (1000843), which is not in `RTVE_PROGRAMMES`.
- **Moncloa** video index (only the 6 newest are listed, all already queued). **Nueva Economía Fórum** video page for the Colau breakfast. **iTunes directory** to find the two podcast feeds.
- **Web search** for interviews named in Europa Press reports. It returned usable URLs for three YouTube videos and nothing for the Mediaset interviews.
- YouTube: 0 requests. The 3 YouTube rows come from a search result (2) or an embed on the organiser's own page (1); their dates, channels and lengths are unverified, and the notes say so.
- Not used: news.google.com/rss/search (robots.txt), X, Instagram, TikTok, mitele, atresplayer.

Limits:

- The appearance list is built from what Europa Press and the Atresmedia sitemaps reported, plus the queue itself. Regional radio and TV, local acts without agency coverage and anything said only on social networks are mostly invisible. Colau on Catalan media and Abascal on regional stations are the likeliest blind spots: the followed RAC1 and Catalunya Ràdio feeds had no Colau interview in the window, and I did not check 3Cat beyond what `discover_extra.py` already queued.
- For Abascal and Sánchez I matched queue rows to events by title and date. Vox titles often omit the city and upload days late, so the Zamora and Ávila matches are not verified. Several Vox "GRAN ACTO PÚBLICO" rows are scheduled streams; I took the place from the title and the day from Europa Press.
- Europa Press files were chosen by size (largest cut per event). I did not open them, so I cannot say how much of each is the candidate speaking, and durations are blank.
- Titles of 4 Europa Press rows are rebuilt from the page slug, as marked in the notes.
- No party agenda page was used (pp.es, podemos.info and the others were unreachable in the earlier passes and I did not retry them).
- Congreso and Senado: both chambers are dissolved; I found no intervention by any of the five in the Diputación Permanente in the window, and did not query the Congreso site beyond what `discover_extra.py` does.

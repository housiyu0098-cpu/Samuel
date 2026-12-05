# Verification of Phuket consultant figures against the original reports (CBRE, Knight Frank, Colliers, C9 Hotelworks, Global Property Guide), as of 5 Dec 2026

> **How this was done (read first).**
> - **Fetch method.** WebFetch failed DNS for every allowed host. Pages were therefore read with plain `curl` through the session proxy, using the default user agent with no spoofing. PDFs were converted with `pdftotext`, and chart values were read off rendered page images.
> - **Read in full:**
>   - Knight Frank (KF): Phuket YE2025, Phuket 2024 and the Hotel 2024 report.
>   - C9 Hotelworks: 7 PDFs (Mar 2024 → Oct 2026).
>   - News pages: Bangkok Post, The Nation, Thairath English, Thansettakij.
> - **Not openable:**
>   - **CBRE** (mktgdocs.cbre.com and www.cbre.com), **Colliers** (www.colliers.com), **Global Property Guide** (www.globalpropertyguide.com) and thephuketnews.com all return a Cloudflare "Just a moment…" bot challenge (HTTP 403) to non-browser clients. I did not try to get around it.
>   - CBRE and Colliers figures below are therefore verified only through **news articles that quote the reports**, or are marked **[S]** (seen only in a search-engine summary).
>   - **No GPG figure could be verified.**
> - **Corrections that matter most for the report writer:**
>   1. CBRE's "52% pipeline sales rate / 85% super-luxury" is for **downtown Bangkok**, not Phuket.
>   2. The "Colliers 9M 2025 remaining units by zone" are **C9 Hotelworks** primary-market unit counts.
>   3. KF's "Layan villa average THB 285m / Bang Tao 255.8m / Kamala 234.3m" are the **top of the price range** in KF's own chart, not averages.
>   4. CBRE's "67% foreign buyers" and "+45% sales" are **CBRE's own brokerage transactions**, not the whole market.
>   5. C9's "139k new vs 100k resale" is **April 2025** data, not early 2026.

---

## Q1. Which figures in the earlier notes are confirmed, corrected or not found?

### Takeaway
Of about 50 key figures checked:
- About 30 are confirmed against the original report, or against a news article quoting it.
- 9 are materially corrected (wrong attribution, wrong geography, wrong definition or wrong date).
- The rest are still unverified [S]. These are mainly CBRE H1 2026 detail, Colliers' "Bang Tao 44%", and all GPG yields, because those hosts block non-browser access.

### Cited Findings

**Verification table** (file codes: 01 = `01_supply_absorption_developers.md`, 02 = `02_prices_resale.md`, 03 = `03_tourism_airport_hotels.md`, 04 = `04_rentals_yields_str_law.md`)

| # | Figure (as in earlier notes) | Earlier file | Status | Exact report value | Report / URL and page |
|---|---|---|---|---|---|
| 1 | KF YE2025 condo launches 5,073 (−51.7%) | 01, 02 | **Confirmed** | 5,073 new units, −51.7% YoY | [KF YE2025](https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-year-end-2025-12944.pdf) p.3 text + Fig.1 |
| 2 | KF YE2025 condo sold 4,455 (−24.8%) | 01 | **Confirmed** | 4,455 units; KF says "the sales rate declined by 24.8%", which means volume, not a sell-through rate | same, p.4 Fig.5 |
| 3 | KF cumulative condo supply 42,061 (end-2025) | 01 | **Confirmed + explained** | Fig.1 shows existing 36,988 + new 5,073 = 42,061. So KF **restated** the end-2024 base down from 38,276 to 36,988 (−1,288), which explains the earlier "doesn't add up" note | same, p.3 Fig.1 |
| 4 | KF 2025 launch shares: Bang Tao 30.8, Karon 21.1, Rawai 15.6 | 01 | **Confirmed** | Also Cherngtalay 12.7, Kamala 11.1, Surin 5.8, Nai Yang 3.0 | same, p.3 Fig.2 |
| 5 | KF 2025 sales shares: Bang Tao 32.7, Karon 17.9, Kamala 9.4 | 01 | **Confirmed** | Full list in Q2 table | same, p.4 Fig.6 |
| 6 | KF villas 2025: cumulative 7,789, launched ~774, sold 631 (+12.9%) | 01 | **Confirmed** | 774 launched (−48.2%); existing 7,015 + 774 = 7,789 | same, p.3 Fig.3; p.4 text; p.5 Fig.7 |
| 7 | KF YE2025 condo price: Bang Tao 283,975; Layan ≈197,000; Kamala ≈182,375 /sqm; island 125–160k | 02 | **Confirmed, definition corrected** | Values match. The text says "average selling price", but the chart is titled **"Average Asking price in 2025 on sale"**, so these are asking prices of units on sale | same, p.5 text + Fig.9 |
| 8 | KF YE2025 villa "average" Layan ≈THB 285m, Bang Tao 255.8m, Kamala 234.3m; Cherng Talay/Karon/Bang Jo 150–180m | 02 (flagged as suspicious) | **Corrected** | Fig.10 "Price range for villas" shows these as **range maxima**: Layan 22.8–285.0m, Bang Tao 15.8–255.8m, Kamala 23.9–234.3m. Cherngtalay's max is only 97.4m (Karon 158.5, Bang Jo 182.2). KF's own text, and The Nation copying it, misread the chart | same, p.5 text vs p.6 Fig.10; repeated by [Nation 40067571](https://www.nationthailand.com/business/property/40067571) |
| 9 | KF 2024: 10,458 launched (+148%), 6,156 sold (+60%), supply 38,276 | 01 | **Confirmed** | +148.3%; sold +59.8%; existing 27,818 + 10,458 = 38,276 | [KF 2024](https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-2024-12106.pdf) p.2, p.4 |
| 10 | "Bang Tao 59.6% of new condo supply in 2024" (attributed to Bambooroutes) | 01 | **Re-attributed (confirmed)** | This is a **Knight Frank** figure: Bang Tao 59.6% of 2024 launches | KF 2024 p.2 + chart |
| 11 | KF 2024 "villa supply about 6,660, highest annual growth in a decade" | 02 | **Corrected** | 6,660 is **cumulative**. **1,263 new villa units in 2024 (+50.9%)** was the decade-high growth. KF YE2025 later implies a 2024 base of ≈1,494 launched and 7,015 cumulative (restated) | KF 2024 p.2; KF YE2025 p.3 |
| 12 | KF 2024 average condo price ≈140,000/sqm | 02 | **Confirmed** | ≈THB 140,000/sqm, +0.59% YoY; villa prices THB 5.9m–255m | KF 2024 p.6 |
| 13 | KF hotel 2024 occupancy 79% (73% in 2023) | 03 | **Confirmed** | 79% vs 73%; ARR **THB 5,481 (+10%)**; stock **45,299 rooms**; 18 hotels / >4,100 keys over 2 yrs (+9.1%) | [KF Hotel 2024](https://content.knightfrank.com/research/2972/documents/en/bangkok-phuket-hotel-market-2h-2024-12016.pdf) Phuket section |
| 14 | CBRE H1 2025: 17 projects, 3,711 condo units; −25.3% YoY | 01 | **Confirmed (via news)** | 3,711 condo units / 17 projects (−25.3% YoY); villas 397 (−41.5%) | [Bangkok Post 3096541](https://www.bangkokpost.com/property/3096541/phuket-sees-bumper-year-for-property-market) |
| 15 | CBRE H1 2025 condo sales 3,633 (+21%) | 01 | **Confirmed (via news)** | 3,633 units, +21% YoY; villa sales −21.9% YoY | same |
| 16 | CBRE H2 2025 launches −16.5% HoH | 01 | **Not found in source [S]** | Not in any article I could read. It is consistent with the [S] H1 2026 figures: 3,711 × 0.835 ≈ 3,099 | CBRE pages blocked |
| 17 | CBRE H1 2026: 4,487 launched; +44.8% HoH | 01 | **+44.8% confirmed (via news); 4,487 [S]** | The Nation reports +44.8% vs H2 2025. A search summary of the CBRE PDF gives 4,487 units, +44.8% HoH and **+20.9% YoY** (3,711 × 1.209 = 4,487, which reconciles) | [Nation 40073080](https://www.nationthailand.com/business/property/40073080); [CBRE H1 2026 PDF](https://mktgdocs.cbre.com/2299/7b68866d-cef2-42d1-b483-000a7e5f4bd6-357448943/Phuket-Overall-Figures-H1_2026.pdf) [S] |
| 18 | CBRE H1 2026 sales 4,017 (+10.6% YoY); cumulative sales rate 71.9% | 01 | **[S] only** | Search summary: 4,017 units, +10.3% HoH, +10.6% YoY; 71.9%. Reconciles with 3,633 × 1.106 = 4,017 | CBRE PDF [S] |
| 19 | CBRE H1 2026 villas | — (new) | **[S]** | Search summary: 16 projects / 224 units launched, down HoH and YoY; THB 15–35m the largest launch band | CBRE PDF [S] |
| 20 | "CBRE H1 2026: projects under development 52% sold; super-luxury 85%" (applied to Phuket) | 01 Q2, Q4, Q7 | **Corrected: wrong city** | These are **downtown Bangkok** condo figures: completed 93% (luxury 95%); pipeline 52%; super-luxury 85% | [Nation 40069998](https://www.nationthailand.com/business/property/40069998) (19 Aug 2026); [Thansettakij 666972](https://www.thansettakij.com/real-estate/666972) |
| 21 | CBRE H1 2026 "67% international buyers" (as a Phuket market share) | 01 | **Corrected: definition** | It comes from **CBRE's own transaction data** ("ข้อมูลธุรกรรมของ CBRE"): 67% foreign / 33% Thai; Bang Tao and Cherng Talay the most popular; buyers from UK, Russia, Canada and US | Thansettakij 666972; Nation 40069998 |
| 22 | CBRE "Phuket sales +45% H1 2026" | — | **Definition clarified** | Refers to **CBRE's own residential sales** in Phuket: +45% vs H1 2025 (Thansettakij/Nation), or vs H2 2025 (Bangkok Post). The baseline is inconsistent across articles | Thansettakij 666972; [Bangkok Post 3351330](https://www.bangkokpost.com/property/3351330/phuket-emerges-as-yearround-draw) |
| 23 | CBRE H1 2026 THB 8m+ condo sales +11% | 01 | **Not found [S]** | — | — |
| 24 | CBRE pipeline 28,211; 10,233 scheduled H2 2026; ~11,438 in 2027 | 01 | **Not found [S]** | Search summary repeats 10,233 for H2 2026 | — |
| 25 | 3 projects / 1,196 units completed H1 2026 | 01 | **Confirmed (via news)** | 3 projects, 1,196 units; completed units −56.8% vs H2 2025 (construction delays). The Nation does not name the source, but it appears alongside the CBRE numbers | Nation 40073080 |
| 26 | CBRE H1 2025 cumulative sales rate 65.5% | 01 | **Not found [S]** | — | — |
| 27 | CBRE "9–10% gross yield prime Bang Tao/Laguna" | 04 | **Not found [S]** | No CBRE yield figure in anything readable. A Bangkok Post piece quoting developers (not CBRE) says "rental returns as high as 9–10%" | [Bangkok Post 3145240](https://www.bangkokpost.com/property/3145240/phuket-highend-markets-see-solid-growth) |
| 28 | Colliers 2025: 23 projects, 8,372 condo units, THB 47.35bn | 01 | **Confirmed (via news)** | 8,372 units / 23 projects / THB 47.3bn | [Bangkok Post 3193864](https://www.bangkokpost.com/property/3193864/phuket-investment-poised-to-cool-further-this-year); [Thairath En 2912290](https://en.thairath.co.th/money/business_marketing/marketing_trends/2912290) |
| 29 | Colliers all-residential 2025: >72 projects, >10,312 units | 01 | **Confirmed** | 72 projects, 10,312 units, **THB 81.6bn (81,643m)**; villas **1,100 units / 40 projects / THB 27.2bn** | Bangkok Post 3193864; [Nation 40062052](https://www.nationthailand.com/business/property/40062052) (3 Feb 2026) |
| 30 | Colliers 2024 all-residential 18,515 units, THB 190.1bn; 2021–25 45,066 units, THB 469.72bn | 01 | **Confirmed** | Same; 2023 value THB 134.6bn | same |
| 31 | Colliers 2024 condo 14,718 units / 56 projects (alt. 15,516) | 01 | **14,718 confirmed; 56 projects and 15,516 not found** | "down from 14,718 units in 2024" | [Bangkok Post 3175075](https://www.bangkokpost.com/property/3175075/phuket-property-still-hot) (14 Jan 2026) |
| 32 | Colliers 9M 2025 condo: 4,648 units / 18 projects / THB 36.4bn | 01 | **Confirmed** | Plus 9M villas **872 units / 60 projects / THB 36.7bn**; >85 projects in all; >5,000 units; THB 73.1bn | Bangkok Post 3175075 |
| 33 | Colliers expected 2025 condo launches "around 10,000" | 01 | **Confirmed (preliminary)** | "expects new condo supply declined to around 10,000 units last year". The final figure was 8,372 | same |
| 34 | Colliers villa launches to ease to 1,000–1,500/yr | 01 | **Confirmed** | Down from a **peak of 1,922 units in 2024** (505 in 2023; <100/yr before 2022). Cherngtalay 56% of 9M25 villa supply | same |
| 35 | Colliers 2026 forecast: condo launches 6,000–8,000 | 01 | **Confirmed** | "ease slightly to around 6,000–8,000 units". Also 2026 launch value ≈**THB 71.5bn** (vs 81.6bn in 2025) | Nation 40062052; Bangkok Post 3193864 |
| 36 | "after a two-year surge of nearly 25,000 units" | 01 | **Not found [S]** | Not in the Nation or Bangkok Post Colliers articles | — |
| 37 | Colliers: Bang Tao 44% of 2025 launches | 01 | **Not found [S]** | The Colliers articles list Bang Tao among 6 key areas, with no share. KF's unit share is 30.8% | — |
| 38 | "Colliers 9M 2025 remaining units: Kata/Karon 3,885; Phuket Town 3,405; Mai Khao 2,717; Patong–Kathu 2,631; Kamala 2,132" | 01 Q2/Q7 | **Corrected: wrong consultant and definition** | These are **C9 Hotelworks (Bill Barnett) "residences units available in the primary market"** (Nov 2025; total 43,481). They are not Colliers figures and not "remaining/unsold". Cherngtalay is 21,625 | [C9 Beyond Tourism, Nov 2025](https://www.c9hotelworks.com/wp-content/uploads/2025/11/Beyond-Tourism-Phuket-Real-Estate-Forum-2025.pdf) p.4; Bangkok Post 3175075 |
| 39 | Colliers end-Q4 2024 4,982 unsold in 16 projects (SCMP) | 01 | **Not found** | SCMP not reachable | — |
| 40 | 45,027 residential units for sale, 403 projects; Bang Tao/Cherngtalay 17,388 (39%); Karon ~10% | 01 | **Confirmed; re-dated** | **C9, data as of Sep 2026** (report dated Oct 2026). Rawai 5,334 (12%); condos 83%; branded 11% | [C9 Phuket Property, Hospitality & BR 2026](https://www.c9hotelworks.com/wp-content/uploads/2026/11/Phuket-Property-Hospitality-Branded-Residences-2026.pdf) p.6 |
| 41 | "~40,600 units across 343 developments" | 01 | **Confirmed; re-dated** | **C9, as of Q1 2025**: 40,600 units / 343 developments; condos 33,704 units / 124 projects | [C9 May 2025](https://www.c9hotelworks.com/wp-content/uploads/2025/05/Phuket-Property-Market-Update-Report-May-2025.pdf) p.2 |
| 42 | Branded 5,046 units; 1,102 completing 2026; 2,004 from 2027 | 01 | **Confirmed** | By completion year: 2022 353; 2023 516; 2024 234; 2025 837; 2026 1,102; 2027+ 2,004 (sum 5,046) | C9 Oct 2026 p.7 |
| 43 | "C9: 3,465 branded units on Phuket" | 01, 02, 04 | **Confirmed; definition** | 3,465 = Phuket **launched** branded units in C9's Thailand country count (Sep 2026). Thailand 13,124 launched units, THB 205.3bn | [C9 Thailand BR 2026](https://www.c9hotelworks.com/wp-content/uploads/2026/09/Thailand-Branded-Residences-Market-Review-2026.pdf) |
| 44 | "Condos 94% of supply (60,511 units)" | 01 | **Not found** | C9 says condos **83%** / landed 17% | C9 Oct 2026 p.6 |
| 45 | C9 Mar 2024 branded condo median 160,734/sqm; branded villa 179,260 | 02 | **Confirmed** | Also branded villa median price THB 120m; 3,283 branded units for sale + 975 pipeline = 4,258 | [C9 Mar 2024](https://www.c9hotelworks.com/wp-content/uploads/2024/03/2024-03-phuket-branded-residences-market-update.pdf) |
| 46 | C9 May 2025 branded 181,000 vs non-branded 141,000 (+28%) | 02, 04 | **Confirmed** | Branded villas 162,000 vs non-branded 73,000 /sqm | C9 May 2025 p.3 |
| 47 | "Early 2026 C9: new non-branded 139,000 vs resale 100,000" | 02 | **Corrected: date** | **C9 May 2025, data as of 30 Apr 2025** (C9 + FazWaz). Primary carries a 39% premium over secondary (equivalently resale is −28% vs new) | C9 May 2025 p.3 |
| 48 | "Early 2026 C9 branded 197,745/sqm; Bang Tao–Kamala 212,113" | 02 | **Not found [S]** | Not in C9's Mar 2024, May 2025, Nov 2025 or Oct 2026 reports | — |
| 49 | Condo average ≈THB 144,000/sqm (Bangkok Biznews, mid-2025) | 02 | **Confirmed as C9 median** | C9: condo **median** THB 144,000/sqm "as of 2025"; villas/landed THB 70,000 | C9 May 2025 p.3 |
| 50 | C9 hotel: 2019 ≈72%, 2023 ≈78% | 03 | **Confirmed (MOTS basis)** | 72% (2019), 78% (2023); ADR +43% in 2023 | [C9 Apr 2024](https://www.c9hotelworks.com/wp-content/uploads/2024/04/2024-04-phuket-hotel-market-update.pdf) p.3 |
| 51 | C9 2025: ADR +5%, occupancy −6%; Surin −9%, Bang Tao −2%, Kamala −24% | 03 | **Confirmed** | Full beach table in Q6 | [C9 Mar 2026](https://www.c9hotelworks.com/wp-content/uploads/2026/03/Phuket-Hotel-Tourism-Update.pdf) p.4 |
| 52 | Jun–Sep 2025 ADR +8–10%, occupancy −2 to −5% | 03 | **Confirmed** | Jan–Sep 2025 average: ADR +8%, occupancy −5% | C9 Nov 2025 p.3 |
| 53 | C9 Jan–Sep 2026 occupancy −0.6%, ADR −4.1%; Jan ADR −10.6% | 03 | **Confirmed** | Monthly table in Q6 | C9 Oct 2026 p.4 |
| 54 | C9 Sep 2026 pipeline 30 hotels / 5,517 keys, 85% branded, 2027 peak 2,192, luxury 1,554 | 03 | **Confirmed** | 22% of keys in Bangtao/Cherngtalay (my recount of the table matches every total) | C9 Oct 2026 p.5 |
| 55 | C9 Mar 2026: 41 hotel projects 2026–2030 | 03 | **Confirmed** | **8,344 keys**; ≈3,872 keys / 18 developments scheduled for 2026; Bangtao/Cherngtalay 30% | C9 Mar 2026 p.5 |
| 56 | 2025 full-year occupancy 76.2%, RevPAR THB 4,307, ADR THB 5,652 | 03 | **Not found in any consultant report [S]** | C9 publishes only % changes for 2025 | — |
| 57 | GPG Phuket gross yield 4.86% (Q3 2025); Bangkok 6.04%; Thailand 6.20%; Phuket new apartments $4,115/sqm (Q2 2026) | 02, 04 | **Not verifiable** | GPG blocked (Cloudflare) | — |
| 58 | KF yields: villas 10–15%, condos 5–8% | — (new) | **New, from source** | KF 2024 outlook: "villas … higher rental yields, ranging from 10% to 15% annually, compared to condominiums, which typically offer yields of 5% to 8%" (gross/net not stated) | KF 2024 p.7 |

### Inferences
- The figures most likely to mislead a reader were (a) treating Bangkok's 52%/85% pipeline sell-through as Phuket's, and (b) reading C9's primary-market unit counts by zone as "unsold Colliers inventory". Both should be removed from any Phuket over-supply argument. Phuket has **no** published zone-level unsold figure from any consultant that I could read.
- The CBRE H1 2026 secondary numbers (4,487 / 4,017 / 71.9%) are internally consistent with the CBRE H1 2025 figures confirmed in the Bangkok Post. They are probably genuine, but I could not see them in the PDF itself.

### Gaps
- The CBRE PDFs (H1 2026, H2 2025 and earlier halves) and all Colliers and GPG pages could not be opened: Cloudflare challenge. Zone prices, pipeline by year and definitions from CBRE remain unseen.
- No KF H1 2026 Phuket edition was found. KF's Phuket series appears to be annual (year-end).

---

## Q2. Knight Frank's own tables (YE2025 and 2024), chart-ready

### Takeaway
On KF's basis:
- **Condos:** launches went 4,212 (2023, implied) → 10,458 (2024) → 5,073 (2025). Sales went ≈3,850 → 6,156 → 4,455.
- **Villas:** sales grew three years running to 631 in 2025, while villa launches halved to 774.
- **Price and concentration:** Bang Tao's condo asking price (THB 283,975/sqm) is about 1.8–2.3× every other zone. Bang Tao took 59.6% of 2024 launches, falling to 30.8% in 2025.

### Cited Findings
All from [KF YE2025](https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-year-end-2025-12944.pdf) and [KF 2024](https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-2024-12106.pdf). Values without a label in the chart were read off the bar scale and are marked "≈".

**Table KF-A. Condo supply and sales (units).** Existing + new = cumulative.

| Year | Existing (bar) | New supply | Sold | Source |
|---|---|---|---|---|
| 2015 | ≈7,300 | ≈1,300 | — | YE2025 Fig.1 |
| 2016 | ≈8,600 | ≈1,600 | ≈1,500 | Fig.1 / Fig.5 |
| 2017 | ≈10,300 | ≈3,100 | ≈2,300 | same |
| 2018 | ≈13,500 | ≈2,300 | ≈2,350 | same |
| 2019 | ≈16,000 | ≈4,100 | ≈2,900 | same |
| 2020 | ≈20,300 | ≈1,500 | ≈1,200 | same |
| 2021 | ≈22,000 | ≈0 | ≈800 | same |
| 2022 | ≈22,000 | ≈800 | ≈750 | same |
| 2023 | ≈22,800 | ≈4,000 (4,212 implied by +148.3%) | ≈3,600 (3,852 implied by +59.8%) | same; KF 2024 |
| 2024 | 27,818 | 10,458 | 6,156 (YE2025 chart ≈5,950; implied 5,924) | KF 2024 Fig. |
| 2025 | 36,988 | 5,073 | 4,455 | YE2025 Fig.1, Fig.5 |
| Cumulative end-2025 | **42,061** | | | |

**Table KF-B. Villa supply and sales (units)**

| Year | Existing | New | Sold |
|---|---|---|---|
| 2018 | ≈2,700 | ≈350 | ≈395 |
| 2019 | ≈3,100 | ≈800 | ≈415 |
| 2020 | ≈4,000 | ≈200 | ≈180 |
| 2021 | ≈4,200 | ≈100 | ≈195 |
| 2022 | ≈4,300 | ≈300 | ≈330 |
| 2023 | ≈4,600 | ≈800 | ≈485 (2024 ed.) / ≈520 (2025 ed.) |
| 2024 | 5,397 (2024 ed.) | 1,263 (2024 ed., +50.9%); ≈1,494 implied by 2025 ed. | 573 (2024 ed., +18.1%); ≈555 (2025 ed.) |
| 2025 | 7,015 | 774 (−48.2%) | 631 (+12.9%) |
| Cumulative | 6,660 (end-2024, 2024 ed.); **7,789** (end-2025) | | |

**Table KF-C. Zone shares: condos (%)**

| Zone | 2024 launch share | 2025 launch share | 2024 sold share ("best zone") | 2025 sold share |
|---|---|---|---|---|
| Bang Tao | 59.6 | 30.8 | 68 | 32.7 |
| Karon | — | 21.1 | — | 17.9 |
| Rawai | 5.3 | 15.6 | 6 | 6.9 |
| Cherngtalay | 4.9 | 12.7 | — | 7.5 |
| Kamala | 2.7 | 11.1 | — | 9.4 |
| Surin | — | 5.8 | — | 2.2 |
| Nai Yang | 7.8 | 3.0 | 7 | 7.3 |
| Kata | 7.6 | — | — | 8.3 |
| Patong | 6.1 | — | 8 | 0.8 |
| Layan | 5.2 | — | 11 | 5.0 |
| Nai Harn | 0.8 | — | — | 1.6 |
| Naithon | — | — | — | 0.4 |
| Mai Khao | — | — | — | 0.1 |

**Table KF-D. Condo price by zone (THB/sqm)**

| Zone | 2025 average asking price on sale | 2024 YoY price change |
|---|---|---|
| Mai Khao | 85,415 | +1.5% |
| Nai Yang | 138,030 | +1.9% |
| Naithon | 161,500 | +4.8% |
| Layan | 197,000 | +5.2% |
| **Bang Tao** | **283,975** | **+8.0%** |
| Cherngtalay | 157,500 | 0% |
| Surin | 127,200 | +5.0% |
| Kamala | 182,375 | +7.0% |
| Patong | 125,400 | +6.0% |
| Karon | 147,500 | +3.5% |
| Kata | 148,250 | +5.2% |
| Nai Harn | 161,500 | +6.5% |
| Rawai | 125,000 | +3.8% |
| Island average | 125,000–160,000 range (2025); ≈140,000 (2024, +0.59%) | |

Sources: YE2025 Fig.9 (p.5); KF 2024 "YoY% change in condominium" (p.6).

**Table KF-E. Villa price range by zone, min–max (THB m per unit)**

| Zone | 2024 | 2025 |
|---|---|---|
| Mai Khao | 12.6–112.5 | 15.7–112.5 |
| Nai Yang | 14.8–29.7 | 14.8–33.2 |
| Naithon | 32.3–69.2 | 33.1–79.5 |
| Layan | 25.7–150.0 | 22.8–**285.0** |
| Cherngtalay | 14.2–76.7 | 9.9–97.4 |
| Bang Tao | 22.9–255.8 | 15.8–255.8 |
| Pru Jampa | 18.7–58.4 | 13.9–59.9 |
| Bang Jo | 14.9–95.5 | 13.6–182.2 |
| Manik | 33.5–38.0 | 33.5–57.5 |
| Kamala | 23.9–234.3 | 23.9–234.3 |
| Patong | 5.9–10.9 | 6.9–10.9 |
| Karon | 43.9–59.6 | 29.0–158.5 |
| Kata | 19.9–32.9 | 19.9–32.9 |
| Nai Harn | 35.7–49.9 | 24.5–49.9 |
| Rawai | 26.9–30.9 | 17.9–98.9 |
| Other | 15.9–49.3 | 15.9–120.0 |

**Table KF-F. Villa zone shares (%)**

| Zone | 2024 new supply | 2025 new supply | 2024 sold | 2025 sold |
|---|---|---|---|---|
| Pru Jampa (Pa Khlok) | 22.9 | 9.2 | 19 | 13.9 |
| Cherngtalay | 18.6 | 14.7 | 27 | 19.9 |
| Bang Tao | 11.8 | 3.9 | 18 ("Bangtao/Other") | 4.5 |
| Bang Jo | 9.1 | 16.3 | 8 | 13.4 |
| Si Sunthon | 3.2 | 18.1 | — | 5.0 |
| Thalang | 5.7 | 17.8 | — | 5.3 |
| Chalong | 5.0 | 7.4 | — | 3.6 |
| Nai Yang | 1.5 | 8.1 | — | 7.2 |
| Layan | 5.0 | 0.9 | 6 | 5.9 |
| Kamala | 4.2 | — | 4 | 3.3 |

Other 2025 sold shares: Patong 3.4, Karon 3.3, Ko Kaeo 3.3, Thepkrasattri 3.0, Manik 1.4, Naithon 1.2, Mai Khao 0.9, Nai Harn 0.8, Saiyuan 0.8.

**Other KF findings**
- **Buyer nationality.** No percentages appear in either report:
  - 2024: buyers "dominated by Russians and Chinese"; Uzbekistan named as a new source.
  - 2025: "Russia, China, Europe, India and the Middle East".
  - Sources: KF 2024 p.4, p.7; KF YE2025 "Key Impacts".
- **Survey scope (KF 2024 p.1):** "condominiums and villas along the western coastline, from Mai Khao Beach to Rawai Beach". KF gives no definition of "new supply" in either report.
- **2026 view (KF YE2025):**
  - Off-plan competition will intensify, with "pricing, promotional campaigns and sales incentives".
  - Secondary-location projects face "slower absorption rates and longer sales periods".
  - Short-term-rental-reliant projects face "greater fluctuations in occupancy and rental income".

### Inferences
- KF restates history between editions:
  - 2024 condo stock was lowered by 1,288 units.
  - 2024 villa launches were raised from 1,263 to ≈1,494.
  - 2024 condo sales were lowered from 6,156 to ≈5,924–5,950.

  Use each edition's own YoY figures, and avoid chaining levels across editions.
- The 2025 condo launch mix spread out from Bang Tao (59.6% → 30.8%) into Karon, Rawai, Cherngtalay and Kamala. Bang Tao still has the highest asking price, and the largest 2024 price rise (+8%).

### Gaps
- KF publishes no buyer-nationality percentages, price bands for condos or unsold counts.

---

## Q3. CBRE Phuket Overall Figures: what can be verified

### Takeaway
CBRE's own PDFs are blocked. The confirmed CBRE Phuket numbers come via the Bangkok Post and The Nation:
- **H1 2025:** 3,711 condo units launched (17 projects, −25.3% YoY); 397 villas (−41.5%); condo sales 3,633 (+21%).
- **Villas:** sales of ~600 units in 2024 (+23%); cumulative villa sales rate of 75% over 2014–2024.
- **H1 2026:** launches +44.8% HoH; 1,196 units completed.

The H1 2026 unit counts (4,487 launched / 4,017 sold / 71.9%) remain [S].

### Cited Findings
- **H1 2025 (CBRE via Bangkok Post):**
  - New launches: condos 3,711, −25.3% YoY, from 17 projects. They were concentrated on the south and southwest coast, where units were 15–20% cheaper than the central west coast. Villas 397, −41.5%.
  - Sales: condos 3,633, +21% YoY; villas −21.9% YoY.
  - Prices: entry-level condos are available below THB 3m per unit. Villa launches mostly sit in the THB 15–35m band on the northwest coast.
  - Buyers: main nationalities Russians, Thais and Europeans.
  - Sources: [Bangkok Post 3096541](https://www.bangkokpost.com/property/3096541/phuket-sees-bumper-year-for-property-market). Implied H1 2024 condo launches ≈4,968 (my arithmetic).
- **CBRE villa research (via Bangkok Post, late 2025):**
  - Villa sales averaged 147 units/yr in 2017–19 and stayed below 200/yr until 2022 (>300). 2024 reached ~600, +23%.
  - Cumulative villa sales rate was 75% for 2014–2024.
  - As of H1 2025:
    - Villas above THB 90m were 6.9% of the villa market, with a 76% cumulative sales rate.
    - Sales rate was 92.8% on the southern east coast and 70.8% on the central west coast.
    - 68% of villa buyers bought for investment; foreigners were 43% (UK, Hong Kong, US).
  - Source: [Bangkok Post 3145240](https://www.bangkokpost.com/property/3145240/phuket-highend-markets-see-solid-growth)
- **H1 2026:**
  - Launches: new condo project launches +44.8% vs H2 2025.
  - Completions: 3 projects / 1,196 units, with completed units −56.8% vs H2 2025 because of construction delays.
  - Source: [Nation 40073080](https://www.nationthailand.com/business/property/40073080)
- **H1 2026, CBRE agency data:**
  - CBRE's own Phuket residential sales rose >45%. Its transaction data shows 67% foreign / 33% Thai buyers, with Bang Tao and Cherng Talay the top locations.
  - The 93% / 52% / 85% sales rates in the same release are **Bangkok downtown**.
  - Sources: [Thansettakij 666972](https://www.thansettakij.com/real-estate/666972); [Nation 40069998](https://www.nationthailand.com/business/property/40069998)
- **H1 2026 [S]** (search-engine summary of the [CBRE H1 2026 PDF](https://mktgdocs.cbre.com/2299/7b68866d-cef2-42d1-b483-000a7e5f4bd6-357448943/Phuket-Overall-Figures-H1_2026.pdf)):
  - Condos: 4,487 launched (+44.8% HoH, +20.9% YoY); 4,017 sold (+10.3% HoH, +10.6% YoY); sell-through ≈71.9%; 10,233 units scheduled for H2 2026.
  - Villas: 16 projects / 224 units launched.

**Table CBRE-A. Condo and villa launches and sales (units)**

| Half | Condo launched | Condo sold | Villa launched | Villa sold | Status |
|---|---|---|---|---|---|
| H1 2024 | ≈4,968 (implied) | ≈3,002 (implied from +21%) | ≈679 (implied from −41.5%) | — | derived |
| H1 2025 | 3,711 (17 proj.) | 3,633 | 397 | −21.9% YoY | confirmed (BP) |
| H2 2025 | ≈3,099 (implied from +44.8%) | ≈3,642 (implied from +10.3%) | — | — | derived from [S] |
| H1 2026 | 4,487 | 4,017 | 224 (16 proj.) | — | [S]; +44.8% confirmed |
| 2024 full year | — | — | — | ~600 (+23%) | confirmed (BP) |

### Inferences
- On CBRE's basis, 2025 full-year condo launches ≈ 3,711 + 3,099 ≈ **6,810**, and sales ≈ **7,275**. Both sit between KF (5,073 / 4,455) and REIC (see Q7).
- Measured as H1 2026 ÷ H1 2025, condo sales growth (+10.6%) lagged launch growth (+20.9%). That is a mild absorption headwind, even though CBRE's agency deals rose 45%.

### Gaps
- No access to CBRE's zone prices, pipeline by year, cumulative supply, or its "new launch" definition. CBRE's hotel figures were also not accessible.

---

## Q4. Colliers Thailand: launches, forecasts and definitions

### Takeaway
Colliers counts all residential launches: condo + villa + housing. On that basis:
- **2024:** 18,515 units, THB 190.1bn (the peak); condos 14,718.
- **2025:** 10,312 units / 72 projects / THB 81.6bn; condos 8,372 / 23 projects / THB 47.3bn; villas 1,100 / 40 projects / THB 27.2bn.
- **2026 forecast:** condo launches of 6,000–8,000 units and total launch value of about THB 71.5bn.

The "Bang Tao 44%" figure was not found in any readable Colliers-sourced article.

### Cited Findings
- **2021–2025:** 45,066 residential units, THB 469.72bn. **2024:** 18,515 units, THB 190,112m. **2023 value:** THB 134.6bn — [Nation 40062052](https://www.nationthailand.com/business/property/40062052) (3 Feb 2026); [Bangkok Post 3193864](https://www.bangkokpost.com/property/3193864/phuket-investment-poised-to-cool-further-this-year)
- **2025 total:**
  - All residential: 72 projects, 10,312 units, THB 81.6bn.
  - Condos: 8,372 units / 23 projects / THB 47.3bn.
  - Villas: 1,100 units / 40 projects / THB 27.2bn.
  - Some projects sold 50–70% within a month.
  - Source: Bangkok Post 3193864.
- **2025 luxury villas:** >1,100 units, 40 projects, THB 27,215m, >58% in Cherng Talay; THB 30–50m is the "sweet spot" — Nation 40062052.
- **9M 2025:**
  - Condos: 4,648 units / 18 projects / THB 36.4bn, in Bang Tao, Cherngtalay, Kata, Karon, Rawai and Phuket Town.
  - Villas: 872 units / 60 projects / THB 36.7bn; Cherngtalay 56% of villa supply.
  - Colliers then estimated 2025 condo launches at "around 10,000", down from 14,718 in 2024.
  - Villa launches peaked at 1,922 units in 2024 (505 in 2023; <100/yr before 2022), with 1,000–1,500/yr expected.
  - Source: [Bangkok Post 3175075](https://www.bangkokpost.com/property/3175075/phuket-property-still-hot) (14 Jan 2026)
- **2026 outlook:**
  - Condo launches "around 6,000–8,000 units", in Bang Tao, Cherng Talay, Rawai, Kata, Karon and Phuket Town — Nation 40062052.
  - Launch value ≈THB 71.5bn vs 81.6bn in 2025 — Bangkok Post 3193864.

**Table COL-A. Colliers Phuket launches**

| Year | All-resi units | All-resi value (THB bn) | Condo units / projects / value | Villa units / projects / value |
|---|---|---|---|---|
| 2023 | — | 134.6 | — | 505 units |
| 2024 | 18,515 | 190.1 | 14,718 | 1,922 (peak) |
| 9M 2025 | >5,000 (85+ projects) | 73.1 | 4,648 / 18 / 36.4 | 872 / 60 / 36.7 |
| 2025 | 10,312 (72 proj.) | 81.6 | 8,372 / 23 / 47.3 | 1,100 / 40 / 27.2 |
| 2026F | — | ≈71.5 | 6,000–8,000 | 1,000–1,500/yr |

### Inferences
- Colliers' 9M 2025 villa count (872 units, 60 projects, THB 36.7bn) is larger in projects and value than its full-year 2025 villa count (1,100 units, 40 projects, THB 27.2bn). The full-year figure is probably a narrower "luxury villa" cut. Do not subtract one from the other.
- Colliers 2025 condo (8,372) vs KF (5,073): KF surveys only the west coast from Mai Khao to Rawai (KF 2024 p.1). Colliers' list includes Phuket Town, and CBRE notes H1 2025 launches skewed to the south and southwest. KF's narrower geography therefore explains at least part of the gap. Phase counting may explain the rest; this is unconfirmed.

### Gaps
- The Colliers report PDFs themselves were not openable. Not verified: Bang Tao 44%; 2024 = 56 projects; the 15,516 alternative; "two-year surge of nearly 25,000"; end-2024 unsold 4,982.

---

## Q5. C9 Hotelworks property data: supply by zone, branded, villa vs condo prices

### Takeaway
C9 counts **units on the market**, which includes completed-unsold and off-plan stock in the primary market. That count was:
- 40,600 units / 343 developments in **Q1 2025**
- 43,481 in **Nov 2025**
- 45,027 / 403 properties in **Sep 2026**

Bang Tao/Cherngtalay holds 39–54% of it depending on the edition. Condos are 83% of units and branded residences 11–12%.

On prices, the condo median is THB 144k/sqm against THB 70k for villas/landed homes (2025). Branded condos carry a 28% premium. New non-branded condos sell at a 39% premium over resale (139k vs 100k, Apr 2025).

### Cited Findings
**Table C9-A. Residential units on the market by zone**

| Zone | Q1 2025 (C9 May 2025) | Nov 2025 (C9 forum; share of THB 455bn value) | Sep 2026 (C9 Oct 2026) |
|---|---|---|---|
| Bang Tao / Cherngtalay | 16,381 (54% of top-5) | 21,625 (48%) | 17,388 (39%; 145 properties) |
| Rawai | 4,931 (16%) | 5,149 (12%) | 5,334 (12%; 45 props) |
| Karon / Kata-Karon | 3,885 (13%) | 3,885 (8%) | 4,340 (10%; 21 props) |
| Wichit | 2,976 (10%) | — | 3,007 (7%; 19 props) |
| Si Sunthon | 2,167 (7%) | — | — |
| Kamala | — | 2,132 (5%) | 2,406 (5%; 12 props) |
| Phuket Town | — | 3,405 (7%) | (in "Other") |
| Mai Khao | — | 2,717 (7%) | (in "Other") |
| Patong / Kathu | — | 2,631 (6%) | (in "Other") |
| Pa Klok | — | 672 (1%) | — |
| Siray Bay | — | 634 (2%) | — |
| Chalong Bay | — | 631 (2%) | — |
| Other | — | — | 12,552 (27%; 161 props) |
| **Total** | **40,600** (343 devts; condos 33,704 / 124 proj.; landed 6,896 / 219 proj.) | **43,481** (branded 12% / non-branded 88%) | **45,027** (403 props; condo 83% / landed 17%; branded 11%) |

Sources: [C9 May 2025](https://www.c9hotelworks.com/wp-content/uploads/2025/05/Phuket-Property-Market-Update-Report-May-2025.pdf) p.2; [C9 Beyond Tourism Nov 2025](https://www.c9hotelworks.com/wp-content/uploads/2025/11/Beyond-Tourism-Phuket-Real-Estate-Forum-2025.pdf) p.4 (the zone units sum exactly to 43,481); [C9 Oct 2026](https://www.c9hotelworks.com/wp-content/uploads/2026/11/Phuket-Property-Hospitality-Branded-Residences-2026.pdf) p.6.

- **Market value (Nov 2025):** residential "incoming investment" THB 455bn (US$14bn). Non-branded THB 342.2bn (75%); branded THB 112.6bn (25%) — C9 Nov 2025 p.4.
- **Developers by units (Q1 2025):** RHOM Bho has the most, 4,820 units across 9 projects, followed by Origin, Sansiri, Supalai and Laguna — C9 May 2025 p.2.
- **Resale stock (30 Apr 2025):** 7,036 resale units, of which 3,971 are condos and 3,065 landed — C9 May 2025 p.3 (C9 + FazWaz).

**Table C9-B. Median price per sqm, condo vs villa/landed (THB, 2025)**

| Zone | Condo | Villa / landed |
|---|---|---|
| Cherngtalay | 156,000 | 86,000 |
| Karon | 144,000 | 58,000 |
| Rawai | 130,000 | 73,000 |
| Wichit | 109,000 | 83,000 |
| Si Sunthon | 86,000 | 85,000 |
| Island | 144,000 | 70,000 |

**Table C9-C. Non-branded condos, primary vs secondary (THB/sqm, 30 Apr 2025)**

| Zone | Primary | Secondary | Primary premium |
|---|---|---|---|
| Overall | 139,000 | 100,000 | +39% |
| Cherngtalay | 147,000 | 108,000 | +36% |
| Karon | 148,000 | 103,000 | +44% |
| Rawai | 122,000 | 100,000 | +22% |

**Table C9-D. Median sales price, one-bedroom condo of 30–40 sqm (THB m, 2025)**

| Zone | Price |
|---|---|
| Cherngtalay | 5.6 |
| Karon | 4.8 |
| Si Sunthon | 4.1 |
| Rawai | 3.8 |
| Wichit | 3.0 |

Top-end asking prices: one-bedroom up to THB 19.4m in Cherngtalay; three-bedroom villas up to THB 137.9m in Cherngtalay — C9 May 2025 p.3.

**Table C9-E. Branded vs non-branded (THB/sqm)**

| Date | Branded condo | Non-branded condo | Branded villa | Non-branded villa |
|---|---|---|---|---|
| Mar 2024 | 160,734 (median) | — | 179,260 (median); median unit price THB 120m | — |
| 2025 | 181,000 (average) | 141,000 | 162,000 | 73,000 |

Sources: [C9 Mar 2024](https://www.c9hotelworks.com/wp-content/uploads/2024/03/2024-03-phuket-branded-residences-market-update.pdf); C9 May 2025 p.3.

**Table C9-F. Branded residences in the primary market and pipeline, by completion year (units, Sep 2026)**

| 2022 | 2023 | 2024 | 2025 | 2026 | 2027+ | Total |
|---|---|---|---|---|---|---|
| 353 | 516 | 234 | 837 | 1,102 | 2,004 | 5,046 |

Share of branded units by area: Bang Tao/Cherngtalay 50%, Rawai 20%, Kamala 15%, Chalong 8%, Patong 4%, Others 3% — C9 Oct 2026 p.7.

Branded-unit counts by definition:

| Date | Units | Definition | Source |
|---|---|---|---|
| Mar 2024 | 4,258 | 3,283 for sale + 975 pipeline | C9 Mar 2024 |
| Sep 2026 | 3,465 | launched | [C9 Thailand BR 2026](https://www.c9hotelworks.com/wp-content/uploads/2026/09/Thailand-Branded-Residences-Market-Review-2026.pdf) |
| Sep 2026 | 5,046 | primary + pipeline | C9 Oct 2026 |

### Inferences
- C9's "units on the market" rose about 11% between Q1 2025 and Sep 2026 (40,600 → 45,027), even as KF and Colliers launches fell. Stock on the market is accumulating, not clearing.
- Cherngtalay's count fell from 21,625 (Nov 2025) to 17,388 (Sep 2026) while the total rose. That suggests either a re-zoning of the "Bang Tao / Cherngtalay" boundary or real absorption there. I cannot tell which.
- C9's villa/landed median per sqm (THB 70k) is below condos (THB 144k) because villas include land and larger built areas. Per-sqm villa vs condo comparisons are not like-for-like.

### Gaps
- C9 publishes no sales or absorption rate and no unsold split (completed vs off-plan).

---

## Q6. Hotel performance and pipeline (C9 and Knight Frank)

### Takeaway
- **Occupancy level depends on basis.** On the MOTS basis it was ~72% in 2019 and ~78% in 2023. On the STR basis C9 shows 64% (2023) and 69% (2024); KF shows 79% (2024).
- **ADR:** hit a record THB 5,241 (C9) or THB 5,481 (KF) in 2024.
- **2025:** rate over occupancy (ADR +5%, occupancy −6%).
- **Jan–Sep 2026:** occupancy −0.6% and ADR −4.1%, though ADR was up in every month from July.
- **Pipeline:** C9 counts 30 hotels / 5,517 keys (Sep 2026), peaking in 2027 at 2,192 keys.

### Cited Findings
**Table H-A. Phuket hotel occupancy and ADR by source**

| Year | C9 (MOTS basis) | C9 (STR basis) occupancy | C9 ADR (THB) | KF occupancy | KF ADR/ARR (THB) |
|---|---|---|---|---|---|
| 2019 | 72% | — | — | — | — |
| 2023 | 78% | 64% | 4,717 | 73% | ≈4,983 (implied from +10%) |
| 2024 | — | 69% | 5,241 (+11%) | 79% | 5,481 (+10%) |
| 2025 | — | −6% YoY (≈65% implied if relative) | +5% (≈5,500 implied) | — | — |
| Jan–Sep 2025 | — | −5% | +8% | — | — |
| Jan–Sep 2026 | — | −0.6% YoY | −4.1% YoY | — | — |

Sources: [C9 Apr 2024](https://www.c9hotelworks.com/wp-content/uploads/2024/04/2024-04-phuket-hotel-market-update.pdf) p.3 (MOTS); [C9 Feb 2025](https://www.c9hotelworks.com/wp-content/uploads/2025/02/Phuket-Hotel-Tourism-Market-Review_February-2025.pdf) (STR); [C9 Mar 2026](https://www.c9hotelworks.com/wp-content/uploads/2026/03/Phuket-Hotel-Tourism-Update.pdf) p.4; [C9 Nov 2025](https://www.c9hotelworks.com/wp-content/uploads/2025/11/Beyond-Tourism-Phuket-Real-Estate-Forum-2025.pdf) p.3; [C9 Oct 2026](https://www.c9hotelworks.com/wp-content/uploads/2026/11/Phuket-Property-Hospitality-Branded-Residences-2026.pdf) p.4; [KF Hotel 2024](https://content.knightfrank.com/research/2972/documents/en/bangkok-phuket-hotel-market-2h-2024-12016.pdf). None of these reports gives a RevPAR level.

**Table H-B. 2025 vs 2024 by location (C9/STR, % change)**

| Location | Occupancy | ADR |
|---|---|---|
| Phuket market-wide | −6 | +5 |
| Surin | −9 | +21 |
| Bangtao | −2 | +20 |
| Phuket Town | −13 | +18 |
| Mai Khao | −2 | +11 |
| Patong | −8 | +11 |
| Karon | +3 | +4 |
| Kamala | −24 | +4 |
| Nai Yang–Naithon | −1 | −2 |

ADR by chain scale, 2025: Luxury +5, Upper Upscale +1, Upscale +2, Upper Midscale −5, Midscale +9. Other C9 notes for 2025: Surin has the highest ADR and lowest occupancy; Patong the highest occupancy; Kamala's ADR is 40% above Bangtao's — C9 Mar 2026 p.4.

**Table H-C. 2026 vs 2025 by month (C9/STR, % change)**

| Month | Occupancy | ADR |
|---|---|---|
| Jan | −0.9 | −10.6 |
| Feb | +2.3 | −4.0 |
| Mar | +1.7 | −0.1 |
| Apr | −9.9 | −8.8 |
| May | −0.4 | −4.3 |
| Jun | −6.2 | −2.5 |
| Jul | +5.3 | +6.0 |
| Aug | +4.3 | +1.6 |
| Sep | −1.7 | +4.2 |
| **Jan–Sep** | **−0.6** | **−4.1** |

Source: C9 Oct 2026 p.4.

**Table H-D. C9 hotel pipeline, Sep 2026 (30 hotels, 5,517 keys)**

| Opening year | Hotels | Keys |
|---|---|---|
| 2026 (remaining) | 2 | 291 |
| 2027 | 13 | 2,192 |
| 2028 | 6 | 977 |
| 2029 | 4 | 1,375 |
| 2030 | 1 | 170 |
| 2033 | 1 | 252 |
| TBA | 3 | 260 |

By chain scale (my recount of C9's table): Luxury 1,554 (28%); Upper Upscale 1,740; Upscale 1,271; Upper Midscale 863; Midscale 89 (plus Ibis Styles Kamala, keys TBA). 85% of keys are branded; 22% are in Bangtao/Cherngtalay. Source: C9 Oct 2026 p.5.

**Earlier pipeline snapshots and room stock**
- **C9 Mar 2026:** 41 projects / 8,344 keys for 2026–2030, of which ≈3,872 keys / 18 developments are due in 2026.
  - By location: Bangtao/Cherngtalay 2,493 keys (30%); Other 2,387 (29%); Patong 1,186 (14%); Mai Khao 1,039 (12%); Nai Harn 660 (8%); Rawai 579 (7%).
  - Upper upscale is 36% of existing supply.
  - Registered accommodation is expected to pass 100,000 keys in 2026.
  - Source: C9 Mar 2026 p.5.
- **C9 Nov 2025:** 5,208 pipeline keys for 2026–2029; 102,109 registered keys by 2029.
- **C9 Feb 2025:** 99,954 keys / 1,468 properties by 2028; 2025–28 pipeline of 20 properties / 4,216 keys.
- **KF (2024 stock):** **45,299 hotel rooms**; 18 hotels / >4,100 keys over 2025–26 (+9.1%).

### Inferences
- C9's occupancy levels changed basis between editions: MOTS 78% for 2023 vs STR 64% for 2023. Never mix C9 editions in one series. KF's 79% for 2024 is closer to MOTS-type levels.
- The pipeline fell from 8,344 keys (Mar 2026) to 5,517 (Sep 2026), and 2026 openings from ≈3,872 to 291. So most of the 2026 cohort opened during the year, or slipped out of the list: Riu Palace, Radisson Layan and Wyndham Grand Surin are absent in September. Roughly 3,000–3,500 new keys therefore probably arrived in 2026, which fits the ADR weakness in H1 2026.
- The room-stock bases differ by 2×: KF's 45,299 hotel rooms vs C9's ~100,000 registered keys, which include all licensed accommodation. Any pipeline-percentage figure must state which base it uses.

### Gaps
- No consultant RevPAR level for 2025 or 2026. The earlier THB 4,307 / 76.2% figures remain [S].
- CBRE hotel figures could not be accessed.

---

## Q7. Rental yields, and why the sources disagree on launches

### Takeaway
- **Yields.** No consultant publishes a measured Phuket yield series that I could open. GPG is blocked. KF's 2024 report claims condos yield 5–8% and villas 10–15% (basis unstated). Developer quotes in the press give net 6–8% for Bang Tao luxury villas and gross >10% for Thep Krasattri townhouses. GPG's 4.86% remains [S].
- **Launches.** The 2025 range of 5,073–8,372 condo units reflects different geography and definitions.

### Cited Findings
**Yields**

| Source | Asset | Yield | Basis | Date | Link |
|---|---|---|---|---|---|
| Knight Frank | Condos | 5–8% | Not stated | 2024 report | [KF 2024](https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-2024-12106.pdf) p.7 |
| Knight Frank | Villas | 10–15% | Not stated | 2024 report | same |
| Knight Frank | Condos and pool villas | Qualitative only | — | YE2025 | [KF YE2025](https://content.knightfrank.com/research/2838/documents/en/phuket-villa-condominium-market-year-end-2025-12944.pdf) |
| Sansiri (developer) | Bang Tao/Cherngtalay luxury villa (~THB 40m) | 6–8% | Net, 1-yr lease (THB 300–400k/month; 3-month lets THB 600–700k/month) | 2026 | [Bangkok Post 3351330](https://www.bangkokpost.com/property/3351330/phuket-emerges-as-yearround-draw) |
| Supalai (developer) | Thep Krasattri townhouse (THB 3m) | >10% | Gross (≈THB 36,000/month rent) | 2026 | same |
| Post Today, cited by The Nation | Phuket and Pattaya | ~8–10% | Annual rent / purchase price | 2026 | [Nation 40073080](https://www.nationthailand.com/business/property/40073080) |
| Developers (Princess Villa context) | Phuket | "as high as 9–10%" | Not stated | late 2025 | [Bangkok Post 3145240](https://www.bangkokpost.com/property/3145240/phuket-highend-markets-see-solid-growth) |
| GPG | Phuket | 4.86% [S] | Gross | Q3 2025 | not verifiable (blocked) |

The KF YE2025 qualitative line reads: "relatively strong rental returns… performance… dependent on tourism cycles".

**Launch definitions across sources (2025 condo launches)**

| Source | 2025 condo launches | Definition / scope stated in the source |
|---|---|---|
| Knight Frank | 5,073 | New units launched in KF's survey of condos and villas "along the western coastline, from Mai Khao Beach to Rawai Beach" (KF 2024 p.1); excludes Phuket Town and the east coast; history restated each year |
| CBRE | ≈6,810 (3,711 H1 confirmed + ≈3,099 H2 derived) | Half-yearly "new launches", condos by project; H1 2025 launches skewed to the south/southwest coast. Full definition not visible (PDF blocked) |
| Colliers | 8,372 (23 projects, THB 47.3bn) | Condo projects launched in the year, island-wide incl. Phuket Town; part of an all-residential count of 10,312 units / 72 projects (condo + villa + housing) |
| REIC | 2024: 14,454; H1 2025: 2,113 | Government field survey of all projects on sale, all price tiers. Unsold condos 10,466 (THB 88bn) at end-June 2025; absorption 2.9%/month (7% in 2024); 28 months to sell out — [Bangkok Post 3110282](https://www.bangkokpost.com/property/3110282/phuket-real-estate-cools-in-first-half) |
| Savills | H1 2026: 3,466 condo units / 16 projects [S]; 763 pool villas / 52 projects; 389 villa sales | Savills Thailand — villa figures via [Bangkok Post 3351330](https://www.bangkokpost.com/property/3351330/phuket-emerges-as-yearround-draw) |

**Table L-A. Annual condo launches by source (units)**

| Year | KF | Colliers | CBRE | REIC |
|---|---|---|---|---|
| 2023 | ≈4,212 | — | — | 7,106 |
| 2024 | 10,458 | 14,718 | ≈4,968 (H1 only) | 14,454 |
| 2025 | 5,073 | 8,372 | ≈6,810 | — |
| H1 2026 | — | — | 4,487 [S] | — |
| 2026F | — | 6,000–8,000 | — | — |

**Table L-B. Annual condo sales by source (units)**

| Year | KF | CBRE | REIC |
|---|---|---|---|
| 2023 | ≈3,852 | — | 5,007 |
| 2024 | 6,156 | — | 10,971 |
| H1 2025 | — | 3,633 | 2,192 |
| 2025 | 4,455 | ≈7,275 | — |
| H1 2026 | — | 4,017 [S] | — |

### Inferences
- The 2025 launch gap (KF 5,073 vs Colliers 8,372) is mostly a **scope** difference. KF covers only the west coast from Mai Khao to Rawai; Colliers and REIC are island-wide, including Phuket Town, Kathu and the east and south. KF's figures are best read as "west-coast resort condo" data.
- On every source, 2024 was the launch peak, at 10–15k units, and 2025 roughly halved. The CBRE [S] H1 2026 figure points to a partial rebound to ~9,000/yr annualised, above Colliers' 6,000–8,000 forecast.
- For yields, the only consultant number (KF 5–8% condos) is an unqualified claim, not a measured series. A report should keep using the independent net-yield estimates in `04_rentals_yields_str_law.md` and label KF's range as indicative.

### Gaps
- Not verifiable: GPG Phuket yields and price changes; CBRE yields. No consultant publishes Phuket condo net yields by zone.
- CBRE's and Colliers' own wording of "new launch" (whole project vs released phase) could not be read.

# Verification: Phuket tourism arrivals, source markets and Phuket International Airport (HKT) traffic, as of 5 Dec 2026

Research date: 5 December 2026. This note checks `03_tourism_airport_hotels.md` against pages that were actually opened.

**Method and access**
- WebFetch could not resolve any host. The shell reached allowed hosts through the proxy, so pages were downloaded with curl and read as text.
- **Opened in full:** bangkokpost.com, nationthailand.com, tatnews.org and thairath.co.th.
  - Bangkok Post paywalled paragraphs are served reversed; they were decoded.
- **Blocked:**
  - www.airportthai.co.th returns HTTP 403 (nginx) for every path. No AOT statistics page or file could be opened, so every HKT figure below comes from AOT or airport statements reported by Bangkok Post, Nation or Thairath.
  - thephuketnews.com, khaosodenglish.com and prachachat.net return Cloudflare 403 challenge pages.
- **Tags:** [S] = seen only in a search-engine summary or in the earlier note, not on an opened page.

**Measures (do not mix in one series)**
- (A) TAT Phuket Office / MoTS provincial *visitors* (Thai + foreign).
- (C) HKT total airport passengers, arrivals + departures (AOT / airport director).
- (E) Foreign passengers arriving in Thailand via Phuket airport (immigration measure, quoted by the Tourism Council of Phuket).
- (F) "Tourists flying direct to Phuket", international, with a nationality top-10 (Thai Hotels Association, Southern chapter). Its levels (4.16m for Jan–Oct 2025) sit between E and A.
- (N) Thailand nationwide international arrivals (Ministry of Tourism and Sports, MoTS).

---

## 0. Verification table (earlier note → primary check)

| # | Figure | Where in earlier note (03) | Status | Exact primary value (date, measure) | Primary URL |
|---|---|---|---|---|---|
| 1 | Phuket Jan–Sep 2026 visitors 10,251,244 (−1.57%) | §1 2026 YTD; table 1 | **Confirmed (rounded)** | 10.25m, −1.6% YoY. TAT Phuket Office director Siriwan Siharat. BP 22 Oct 2026. Measure A. | https://www.bangkokpost.com/thailand/general/3341533/phuket-visitors-bring-in-nearly-b400bn |
| 2 | Jan–Sep 2026 foreign 7,603,263 (−2.40%); revenue THB 399.96bn; foreign rev 369.49bn | §1; table 1 | **Confirmed** | Foreign 7.6m (−2.4%), revenue THB 369.49bn (−1.2%). Total revenue THB 399.96bn (about −1%). Thai visitors 2.65m (+1%), revenue THB 30.5bn (+1.8%). | same BP 22 Oct 2026 |
| 3 | Thai visitors ≈2.65m and Thai revenue ≈30.5bn (earlier note: "by subtraction") | §1 Inferences | **Confirmed (now primary)** | Thai 2.65m (+1%), THB 30.5bn (+1.8%) | same |
| 4 | China Jan–Sep 2026 501,045 (+10.75%); Russia still #1 | §2; table 2 | **Confirmed** | "Russia remained Phuket's largest overseas market, while Chinese arrivals rose 10.75% to 501,045." | same |
| 5 | Russia 703,224 (−6.14%), India 432,257 (+0.34%), Kazakhstan 89,903 (−3.16%), Jan–Sep 2026 | §2; table 2 | **Not found on an opened page** [S] | BP gives no number for Russia, India or Kazakhstan. The Phuket News page could not be opened (Cloudflare). | (Phuket News 101968 – blocked) |
| 6 | Jan–Oct 2026 Phuket | gap in §1 | **New** | "Nearly 12 million tourists" Jan–Oct 2026, "more than 400 billion baht"; Phuket #2 by revenue after Bangkok. Deputy governor Romdon Haji-Awae, BP 4 Dec 2026. | https://www.bangkokpost.com/thailand/general/3365940/phukets-tourism-take-tops-b400bn-in-first-10-months |
| 7 | Phuket 2024: 14,511,188 visitors; revenue ~490–498bn (571.6bn outlier) | §1; table 1 | **Corrected (visitors)** | TAT via Gov. Sophon Suwannarat: "at least 13.14 million tourists … a minimum of 497 billion baht" (BP 24 Feb 2025). BP 2 Sep 2025 repeats 13.1m / THB 497bn for 2024. The Phuket Tourist Association instead uses THB 480bn for 2024 revenue (BP 2 Dec 2025). Use **13.14m / THB 497bn** (measure A, TAT). | https://www.bangkokpost.com/business/general/2966670/phuket-eyes-b500bn-in-revenue-for-2025 ; https://www.bangkokpost.com/thailand/general/3097177/phuket-is-apple-of-tourists-eye ; https://www.bangkokpost.com/business/general/3148070/phuket-upbeat-on-high-season-outlook |
| 8 | Phuket 2019: 14,576,466 visitors, THB 442.9bn | §1; table 1 | **Not found on an opened page** [S] | No opened page gave a 2019 provincial total. | – |
| 9 | Phuket 2025 full year: 14,248,853 visitors; foreign 10,748,204 | §1; table 1 | **Not found** [S] | No opened page gave a 2025 full-year provincial total. Partial-year primary points are in table A below. | – |
| 10 | Jan–Oct 2025 revenue >THB 442bn | §1 | **Confirmed** | "From January to October, the island generated more than 442 billion baht." Phuket Tourist Association president Thanet Tantipiriyakit, BP 2 Dec 2025. The **11.47m arrivals** figure is still [S]. | https://www.bangkokpost.com/thailand/general/3148375/phuket-shifts-to-targeting-quality-tourists |
| 11 | Jan–May 2025: 5.85m visitors | §1 | **Confirmed + detail** | 5.85m (+3.14%): Thai 1.59m (+6.7%), foreign 4.26m (+1.9%). Revenue THB 223bn (+5.2%). TAT Phuket deputy director Kamolphan Chalermsakulrat, BP 10 Jul 2025. | https://www.bangkokpost.com/thailand/general/3066404/phuket-sees-5-85-million-visitors-in-first-5-months |
| 12 | Governor target "maintain 14m a year" | §1 Targets | **Confirmed** | "For 2026, Phuket aims to maintain total tourist arrivals at 14 million a year." Gov. Nirat Pongsitthaworn, Nation 24 Feb 2026. (In Feb 2025 the previous governor said "About 13 million visitors a year is considered just right.") | https://www.nationthailand.com/news/tourism/40062895 |
| 13 | 2026 revenue target THB 605bn (+10%) / 550–605bn | §1 Targets | **Corrected (attribution)** | THB 605bn (+10% on 2025) is a **forecast by the Phuket Tourist Association** (Thanet), not a government target. THB 550bn was the association's **2025** year-end target. The provincial government's 2025 goal was THB 500bn (BP 24 Feb 2025). | https://www.nationthailand.com/news/tourism/40059868 ; https://www.bangkokpost.com/business/general/2966670/phuket-eyes-b500bn-in-revenue-for-2025 |
| 14 | "Average stay ~3x 2019, >7 nights" (described as overall) | §6 | **Corrected (scope)** | This applies to **Chinese tourists only** (Alipay data cited by Thanet): spend per trip >THB 30,000, about 4x, and stay ">seven nights", about 3x 2019. Nation 16 Dec 2025. | https://www.nationthailand.com/news/tourism/40059868 |
| 15 | Average stay fell ~20% in 2025 | §6 | **Confirmed + detail** | About 20% drop. Hotels averaged 8–9 nights in Nov 2025 vs 11 nights in Nov 2024; attributed partly to the strong baht. Tourism Council of Phuket, BP 6 Jan 2026. | https://www.bangkokpost.com/business/general/3169469/record-phuket-arrivals-fail-to-lift-revenue |
| 16 | Foreign arrivals via Phuket airport 5.41m (2025) vs 5.29m (2024) | §4 | **Confirmed + detail** | 2025 >5.41m; 2024 5.29m; 2018 5.36m; 2019 5.29m (measure E). China "plunged by over 40% in 2025". | same BP 6 Jan 2026 |
| 17 | HKT 2025: 17.34m (+5.82%) "AOT" / 17.47m (+1.50%) | §4; table 4 | **Corrected** | Airport director Monchai Tanod, BP 18 Jan 2026: **17.4m passengers in 2025 (+1.5% from 17.2m in 2024)**, "including 6.6 million domestic … and 10 million international". **106,581 flights** (48,762 domestic, 57,819 international), +2.8% from 103,675 in 2024. 2019 recovery: passengers 96.44%, flights 92.22%. **The "17.34m +5.82%" figure is not in Nation 40062895** (that page only has the record-day data). | https://www.bangkokpost.com/thailand/general/3177944/phuket-buoyed-by-aviation-tourism-recovery |
| 18 | HKT 2024: 16.39m (attributed to BP 3177944) vs 17.2m | §4; table 4 | **Corrected** | BP 3177944 gives **17.2m** for 2024 and 103,675 flights. 16.39m does not appear there (it may be an AOT fiscal-year figure – unverified). | same |
| 19 | HKT 2019: 18.12m | §4; table 4 | **Consistent (derived)** | Back-calculated from the director's ratios: 17.4m ÷ 0.9644 ≈ **18.0m** passengers; 106,581 ÷ 0.9222 ≈ **115,600** flights. | same (derived) |
| 20 | Record day 14 Feb 2026: 393 flights, 71,613 pax (int'l 247 / 48,582; dom 146 / 23,031) | §4 | **Confirmed + detail** | Exactly as stated. Previous record (2019): 374 flights, 71,387 pax. | https://www.nationthailand.com/news/tourism/40062895 |
| 21 | Runway limited to ~25 movements/hour (cited to Nation 40062895) | §4 | **Confirmed, different source** | Single runway, 25 flights/hour, "already at full capacity", cannot be extended (sea). AOT president Kirati Kitmanawat, Thairath 29 Jan 2024. Nation 16 Dec 2025 adds 25 aircraft parking bays and up to 400 flights/day in peak season. | https://www.thairath.co.th/money/economics/thai_economics/2758822 ; https://www.nationthailand.com/news/tourism/40059868 |
| 22 | Terminal design 12.5m; Phase 2 to ~18–19m; cost THB 6.21bn vs ~10bn; open 2031–32 | §4 | **Partly confirmed / updated** | Thairath Jan 2024: Phase 2 international terminal extension THB 5.8bn → 18m pax/yr, opening "2572–73" (= 2029–30); runway stays at 25/hr. Nation 16 May 2026 (AOT roadmap): Phase 2 **about THB 10bn**, **+5.5m** capacity to "at least 18 million"; design stage to be completed by 2026, project approval sought by 2027. The **2032 opening** is [S] only (Pattaya Mail). | https://www.thairath.co.th/money/economics/thai_economics/2758822 ; https://www.nationthailand.com/news/tourism/40066296 |
| 23 | Second Andaman airport (Phang Nga) "study stage" | §4 | **Confirmed + detail** | Site at Khok Kloi / Lo Yung, Takua Pa, about 7,300 rai. About THB 80bn, 2 runways, 22.5m pax/yr, 43 flights/hr, 23.4 km from HKT. PSU feasibility study due Aug 2024 (Thairath, Jan 2024). No 2026 status found. | https://www.thairath.co.th/money/economics/thai_economics/2758822 |
| 24 | Middle East conflict start date unknown; "36 Phuket cancellations of 134" | §3, §4 | **Corrected / filled** | Airspace closures began **28 Feb 2026**. From 28 Feb to 4 Mar 2026: 328 flights affected across AOT airports (327 cancelled) and 49,688 passengers, of whom **16,062 at Phuket**. Airlines: EL AL, Emirates, Qatar, Etihad, Gulf Air, Thai AirAsia X. Nation 4 Mar 2026. The "36 of 134" figure was not checked. | https://www.nationthailand.com/news/general/40063307 |
| 25 | Thailand 2025: 32,974,321; top markets | §3; table 3 | **Confirmed** | 32,974,321 arrivals; THB 1.53tn. Malaysia 4,520,856; China 4,473,992; India 2,487,319; Russia 1,898,837; South Korea 1,555,227. MoTS, Nation 6 Jan 2026. | https://www.nationthailand.com/news/general/40060860 |
| 26 | Thailand 2024: 35.55m | table 3 | **Confirmed (rounded)** | "Of the 35.5 million international arrivals last year…" (Gov. Sophon, BP 24 Feb 2025). | https://www.bangkokpost.com/business/general/2966670/phuket-eyes-b500bn-in-revenue-for-2025 |
| 27 | Thailand 2019 ~39.9m | table 3 | **Not found** [S] | – | – |
| 28 | Thailand Jan–Oct 2026: 25,464,306 (−4.59%) | §3; table 3 | **Confirmed + detail** | 25,464,306 (−4.59%). Spending THB 1,241,067m (−2.85%). China 4,244,376 (+12.44%), Malaysia 3,226,484 (−16.34%), India 1,924,417, Russia 1,414,341, South Korea 932,066 (−26.86%). MoTS, Nation 2 & 5 Nov 2026. | https://www.nationthailand.com/news/40073019 ; https://www.nationthailand.com/news/tourism/40073122 |
| 29 | Thailand Jan–Nov 2026: ~28.1m (−4.48%) | §3; table 3 | **Confirmed + detail** | >28.1m from 1 Jan to **28 Nov** (−4.48%), about THB 1.37tn. China 4,503,603; Malaysia 3,517,930; India 2,126,287; Russia 1,621,507; South Korea 1,025,944. November expected 2.8–2.9m (vs forecast 2.71m). Minister Surasak, Nation 30 Nov 2026. | https://www.nationthailand.com/news/tourism/40074097 |
| 30 | 2026 target 36.7m → 31.5m | §3 | **Confirmed** | TAT target 36.7m (Nation 6 Jan 2026). Later raised from a 31.2m forecast to **31.5m** "to support 3% GDP growth", still about 4.5% below 2025. TAT aimed for 6m arrivals across Nov–Dec. Nation 18 Nov 2026. The intermediate "33m" figure is [S]. | https://www.nationthailand.com/news/general/40060860 ; https://www.nationthailand.com/news/tourism/40073622 |
| 31 | "China weakness" listed as a 2026 slowdown reason | §3 | **Corrected (nuance)** | China **grew** in 2026: +15.2% in Jan–Sep (UTCC), +12.44% in Jan–Oct (MoTS). It is the only top-5 market growing. The drag comes from Malaysia (−16%), South Korea (−25% to −27%) and India and Russia (slightly negative). A late-November dip was linked to "a reduction in flights from China". | https://www.nationthailand.com/news/tourism/40073067 ; https://www.nationthailand.com/news/tourism/40073122 ; https://www.nationthailand.com/news/tourism/40074097 |
| 32 | TAT 2027 target "34m arrivals" (cited to Nation 40073067) | §7; table 6 | **Corrected (attribution)** | 34m (+7.9%; range 32.57–35.44m; revenue about THB 1.63tn) is the **UTCC forecast**. TAT's published 2027 goals are: revenue **+5% or more**; long-haul **11m visitors / THB 730bn**. 2026 long-haul target is 10.7m / THB 690bn, expected about 10.77m. No TAT total-arrivals target for 2027 was found. | https://www.nationthailand.com/news/tourism/40073067 ; https://www.nationthailand.com/news/40073373 ; https://www.nationthailand.com/news/tourism/40073044 |
| 33 | Visa-free cut 60→30 days from 15 Sep 2026; Royal Gazette 31 Aug 2026 | §3, §6 | **Confirmed + detail** | TAT 1 Sep 2026 (details in §5 below). Russia, China and Kazakhstan are **not** on the 60-country list; they stay under separate bilateral arrangements. | https://www.tatnews.org/2026/09/thailand-introduces-new-30-day-and-15-day-visa-exemption-rules-from-15-september/ |
| 34 | Virgin Atlantic LHR–HKT 3x weekly from 18 Oct 2026 | §4 routes | **Confirmed + detail** | Details in §4 below. | https://www.tatnews.org/2026/10/tat-welcomes-virgin-atlantic-inaugural-london-heathrow-phuket-flight/ ; https://www.tatnews.org/2026/11/tat-joins-virgin-atlantic-holidays-to-promote-london-heathrow-phuket-service/ |
| 35 | Kuwait Airways new from 27 Oct 2026; Belavia Minsk–Phuket from 29 Oct 2026 | §4 routes | **Confirmed + detail** | Details in §4 below. | https://www.tatnews.org/2026/10/tat-welcomes-kuwait-airways-inaugural-kuwait-phuket-flight/ ; https://www.tatnews.org/2026/10/tat-welcomes-belavias-first-minsk-bangkok-flight-ahead-of-phuket-route-launch/ |
| 36 | "Sofia to Siberia" route expansion | §4 | **Confirmed (Sofia leg)** | GullivAir Sofia–Phuket, once weekly, A330-200 with 240 seats. Inaugural GBG701 departed Sofia 5 Nov 2026, arriving 6 Nov. TAT 9 Nov 2026. Siberia leg not checked. | https://www.tatnews.org/2026/11/tat-targets-balkan-market-growth-through-new-air-access-and-travel-trade-partnerships/ |
| 37 | Edelweiss Zurich, SAS Copenhagen, Norse Gatwick, Emirates 3x daily | §4 routes | **Not verified** [S] (Norse partly) | TAT (19 Oct 2026) says only that "British Airways, TUI and Norse Atlantic Airways provide seasonal connections to Bangkok and Phuket from London Gatwick and Manchester". | https://www.tatnews.org/2026/10/tat-welcomes-virgin-atlantic-inaugural-london-heathrow-phuket-flight/ |
| 38 | International PSC THB 730→1,120 from 20 Jun 2026 | §4 | **Confirmed (headline)** | Nation related-headline: "AOT to raise international departure PSC to THB 1,120 from June 20" (20 Feb 2026). TAT page title confirms the date. | https://www.nationthailand.com/news/general/40063307 (related list); https://www.tatnews.org/2026/05/airports-of-thailand-to-raise-international-passenger-service-charge-from-20-june-2026/ |
| 39 | DTV holder counts | §6 gap | **Not found** | No official DTV statistics on any opened page. The only figure (>35,000 applicants in the first year, to Jul 2025) is [S], from IMI Daily / SCMP. | – |
| 40 | Russian residents in Phuket 15–30k (up to 60k) | §6 | **Not verified** [S] | No official Phuket Immigration resident count was found on any opened page. | – |

---

## 1. Phuket visitor arrivals and revenue 2019, 2023, 2024, 2025, 2026 YTD, and the 2026 target vs actual

### Takeaway
On TAT's provincial measure, Phuket had about 13.14m visitors and THB 497bn in revenue in 2024. The 14.5m figure for 2024 in the earlier note is not supported.

2026 is running slightly below 2025:
- Jan–Sep 2026: 10.25m visitors (−1.6%) and THB 399.96bn (about −1%).
- Foreign visitors: 7.6m (−2.4%). Thai visitors: 2.65m (+1%).
- Jan–Oct 2026: "nearly 12m" visitors and ">THB 400bn".

The governor's 2026 aim is to "maintain" 14m visitors. The often-quoted THB 605bn is a private-sector forecast, not an official target.

### Cited Findings
- **Jan–Sep 2026** (TAT Phuket Office, measure A) [BP, 22 Oct 2026](https://www.bangkokpost.com/thailand/general/3341533/phuket-visitors-bring-in-nearly-b400bn):
  - 10.25m visitors (−1.6% YoY); revenue THB 399.96bn (about −1%).
  - Thai: 2.65m (+1%), THB 30.5bn (+1.8%).
  - Foreign: 7.6m (−2.4%), THB 369.49bn (−1.2%).
- **Jan–Oct 2026:** "Nearly 12 million tourists visited the province between January and October, generating more than 400 billion baht." Phuket ranked 2nd nationwide by tourism revenue after Bangkok (deputy governor Romdon Haji-Awae, 3 Dec lecture). [BP, 4 Dec 2026](https://www.bangkokpost.com/thailand/general/3365940/phukets-tourism-take-tops-b400bn-in-first-10-months)
  - The same speech: "As of Wednesday, international arrivals had exceeded 15 million." The measure is not stated; it is too high for foreign visitors (7.6m by September), so it is probably airport passenger throughput. Do not chart it.
- **2026 target:** "For 2026, Phuket aims to maintain total tourist arrivals at 14 million a year" (Gov. Nirat Pongsitthaworn). [Nation, 24 Feb 2026](https://www.nationthailand.com/news/tourism/40062895)
- **2026 revenue:** the Phuket Tourist Association forecast +10% on 2025, to about THB 605bn. Expected source-market order: Russia, India, China. [Nation, 16 Dec 2025](https://www.nationthailand.com/news/tourism/40059868)
- **2025 partial-year points** (TAT Phuket unless noted):
  - Jan–May 2025: 5.85m (+3.14%); Thai 1.59m (+6.7%); foreign 4.26m (+1.9%); revenue THB 223bn (+5.2%). Average hotel occupancy 82%. June 2025: 1.71m visitors (582,555 Thai, 1.13m foreign), >THB 35bn. [BP, 10 Jul 2025](https://www.bangkokpost.com/thailand/general/3066404/phuket-sees-5-85-million-visitors-in-first-5-months)
  - Jan–Jul 2025: about 7.6m visitors, THB 290bn. July: 887,000 visitors, 43% of them European. [BP, 2 Sep 2025](https://www.bangkokpost.com/thailand/general/3097177/phuket-is-apple-of-tourists-eye)
  - Jan–Apr 2025 revenue: THB 188.99bn (PR Office Region 6). [Nation, 30 May 2025](https://www.nationthailand.com/business/economy/40050632)
  - Jan–Oct 2025 revenue: ">442 billion baht"; year-end target THB 550bn (Phuket Tourist Association). [BP, 2 Dec 2025](https://www.bangkokpost.com/thailand/general/3148375/phuket-shifts-to-targeting-quality-tourists)
  - 2025 provincial goal: THB 500bn (Gov. Sophon). [BP, 24 Feb 2025](https://www.bangkokpost.com/business/general/2966670/phuket-eyes-b500bn-in-revenue-for-2025)
- **2024 full year** (TAT, as quoted by the governor): "at least 13.14 million tourists … a minimum of 497 billion baht". [BP, 24 Feb 2025](https://www.bangkokpost.com/business/general/2966670/phuket-eyes-b500bn-in-revenue-for-2025)
  - Repeated as 13.1m / THB 497bn. [BP, 2 Sep 2025](https://www.bangkokpost.com/thailand/general/3097177/phuket-is-apple-of-tourists-eye)
  - The association uses THB 480bn for 2024. [BP, 2 Dec 2025](https://www.bangkokpost.com/business/general/3148070/phuket-upbeat-on-high-season-outlook)
- **2023:** only H1 2023 was found. 1.8m foreign tourists (+259%; 68% of pre-Covid) and 1.6m domestic (82% of pre-Covid). The Thai Hotels Association expected 14m for the whole of 2023 (Knight Frank data, via Thairath, 4 Aug 2023). [Thairath](https://www.thairath.co.th/money/economics/thai_economics/2714757)

#### Table A – Phuket provincial visitors and revenue (measure A, TAT Phuket Office unless noted)
| Period | Total visitors | Foreign | Thai | Revenue THB bn | YoY | Source (date) |
|---|---|---|---|---|---|---|
| 2019 | 14.58m [S] | n/a | n/a | 442.9 [S] | – | not verified |
| 2024 | **13.14m** | n/a | n/a | **497** (assoc.: 480) | – | [BP 24 Feb 2025](https://www.bangkokpost.com/business/general/2966670/phuket-eyes-b500bn-in-revenue-for-2025) |
| 2025 Jan–May | 5.85m | 4.26m | 1.59m | 223 | +3.14% / foreign +1.9% | [BP 10 Jul 2025](https://www.bangkokpost.com/thailand/general/3066404/phuket-sees-5-85-million-visitors-in-first-5-months) |
| 2025 Jan–Jul | ~7.6m | n/a | n/a | 290 | – | [BP 2 Sep 2025](https://www.bangkokpost.com/thailand/general/3097177/phuket-is-apple-of-tourists-eye) |
| 2025 Jan–Sep (derived) | ≈10.42m | ≈7.79m | ≈2.62m | ≈404 | – | back-calculated from the 2026 YoY rates |
| 2025 Jan–Oct | 11.47m [S] | n/a | n/a | >442 | – | [BP 2 Dec 2025](https://www.bangkokpost.com/thailand/general/3148375/phuket-shifts-to-targeting-quality-tourists) |
| 2025 full year | 14.25m [S] | 10.75m [S] | n/a | not found (assoc. target 550) | – | not verified |
| 2026 Jan–Sep | **10.25m** | **7.6m** | **2.65m** | **399.96** (foreign 369.49; Thai 30.5) | −1.6% / foreign −2.4% / Thai +1% | [BP 22 Oct 2026](https://www.bangkokpost.com/thailand/general/3341533/phuket-visitors-bring-in-nearly-b400bn) |
| 2026 Jan–Oct | "nearly 12m" | n/a | n/a | ">400" | – | [BP 4 Dec 2026](https://www.bangkokpost.com/thailand/general/3365940/phukets-tourism-take-tops-b400bn-in-first-10-months) |
| 2026 target | "maintain 14m" (governor) | – | – | 605 = association forecast | – | [Nation 24 Feb 2026](https://www.nationthailand.com/news/tourism/40062895); [Nation 16 Dec 2025](https://www.nationthailand.com/news/tourism/40059868) |

### Inferences
- The 2024 → 2026 numbers do not fit one series. TAT's 2024 total (13.14m) is lower than the [S] aggregator figure (14.51m), while 2026 Jan–Oct is "nearly 12m". At the 2026 run-rate (about 1.2m a month in Q4 high season), the full year is roughly 14m. That would mean either 2024 was undercounted at the time, or the series was revised.
  - Recommendation: chart only like-for-like YTD comparisons (Jan–Sep 2025 vs 2026) and quote 2024 as "13.14m (TAT, as reported Feb 2025)".
- Revenue per visitor (Jan–Sep 2026): foreign ≈ THB 48,600; Thai ≈ THB 11,500. Foreign visitors are 74% of headcount and 92% of revenue.
- **2026 vs target:** visitors are on track for about 14m, i.e. the governor's "maintain 14m". Revenue for Jan–Sep was flat to down (−1%), so the association's +10% / THB 605bn forecast will be missed by a wide margin. That is an inference; no full-year figure exists yet.

### Gaps
- No primary 2019, 2023 or 2025 full-year provincial totals. thephuketnews.com, which carries the TAT Phuket monthly releases, was blocked by Cloudflare.
- No Jan–Oct 2026 foreign/Thai split.

---

## 2. Phuket's top international source markets 2025 and 2026 YTD; is Russia #1; how far China has fallen

### Takeaway
Russia is Phuket's #1 foreign market on every measure checked:
- Jan–Oct 2025 direct-flight arrivals: Russia 832,976, about 1.7x India (488,387) and China (476,743).
- Jan–Sep 2026: TAT confirms Russia is still #1.

China fell more than 40% in 2025 and was at about 30% of its 2019 level (local industry estimates). It is recovering in 2026: +10.75% to 501,045 in Jan–Sep. India was #2 in 2025.

### Cited Findings
- **Jan–Oct 2025, tourists flying direct to Phuket** (measure F: Thai Hotels Association southern chapter, via BP): total 4.16m (vs 4.09m), 97.5% of the 2019 total. [BP, 12 Nov 2025](https://www.bangkokpost.com/business/general/3135556/phuket-arrivals-prove-to-be-resilient)
  - Russia 832,976; India 488,387; China 476,743.
  - Places 4–10, in order: Australia, UK, Germany, Malaysia, South Korea, France, Kazakhstan.
  - The same article says direct flights to Phuket from China's second-tier cities were "significantly reduced", cutting Chinese tour groups.
- **2025, China:** "plunged by over 40% in 2025" and is unlikely to return to pre-pandemic levels (Tourism Council of Phuket). [BP, 6 Jan 2026](https://www.bangkokpost.com/business/general/3169469/record-phuket-arrivals-fail-to-lift-revenue)
  - China "at only 30% of the 2019 level" (Phuket Tourist Association). [BP, 2 Dec 2025](https://www.bangkokpost.com/business/general/3148070/phuket-upbeat-on-high-season-outlook); also "around 30%" in [Nation, 16 Dec 2025](https://www.nationthailand.com/news/tourism/40059868)
- **Jan–Sep 2026** (TAT Phuket): "Russia remained Phuket's largest overseas market, while Chinese arrivals rose 10.75% to 501,045." [BP, 22 Oct 2026](https://www.bangkokpost.com/thailand/general/3341533/phuket-visitors-bring-in-nearly-b400bn)
- **Kazakhstan:**
  - "a large share of Kazakh visitors to Thailand choose Phuket" (Thanet). [Nation, 16 Dec 2025](https://www.nationthailand.com/news/tourism/40059868)
  - Nationwide: 172,282 Kazakh visitors in 2023 (+190%); 136,288 from 1 Jan to 20 Oct 2024 (+16.22%). Average stay 9.8 nights, spend THB 75,080. Bilateral 30-day visa exemption. [TAT, 28 Oct 2024](https://www.tatnews.org/2024/10/tat-welcomes-air-astanas-inaugural-flight-from-astana-to-phuket/)
- **Kuwait:** Phuket attracts 35.06% of Kuwaiti visitors to Thailand. Thailand had 48,049 Kuwaiti arrivals from 1 Jan to 20 Oct 2026; stays average 13.14 nights. [TAT, 27 Oct 2026](https://www.tatnews.org/2026/10/tat-welcomes-kuwait-airways-inaugural-kuwait-phuket-flight/)
- **UK (nationwide):**
  - 891,855 arrivals from 1 Jan to 23 Nov 2026; >1.04m projected for 2026; stay 14.18 days. [TAT, 30 Nov 2026](https://www.tatnews.org/2026/11/tat-joins-virgin-atlantic-holidays-to-promote-london-heathrow-phuket-service/)
  - In 2025 UK arrivals passed 1m for the first time. [TAT, 19 Oct 2026](https://www.tatnews.org/2026/10/tat-welcomes-virgin-atlantic-inaugural-london-heathrow-phuket-flight/)
- **Europe (nationwide):** 6,266,567 visitors from 1 Jan to 31 Oct 2026. [TAT, 9 Nov 2026](https://www.tatnews.org/2026/11/tat-targets-balkan-market-growth-through-new-air-access-and-travel-trade-partnerships/)

#### Table B – Phuket source markets (state the measure)
| Market | Jan–Oct 2025, direct-flight arrivals to Phuket (measure F) | Jan–Sep 2026, TAT Phuket (A) | 2026 YoY |
|---|---|---|---|
| Russia | 832,976 (#1) | #1 (703,224 [S]) | −6.14% [S] |
| India | 488,387 (#2) | 432,257 [S] | +0.34% [S] |
| China | 476,743 (#3) | **501,045** | **+10.75%** |
| Australia | #4 | n/a | n/a |
| UK | #5 | n/a | n/a |
| Germany | #6 | n/a | n/a |
| Malaysia | #7 | n/a | n/a |
| South Korea | #8 | n/a | n/a |
| France | #9 | n/a | n/a |
| Kazakhstan | #10 | 89,903 [S] | −3.16% [S] |

Sources: [BP 12 Nov 2025](https://www.bangkokpost.com/business/general/3135556/phuket-arrivals-prove-to-be-resilient); [BP 22 Oct 2026](https://www.bangkokpost.com/thailand/general/3341533/phuket-visitors-bring-in-nearly-b400bn)

### Inferences
- **Is Russia #1?** Yes, in 2025 and in 2026 YTD.
- **China in 2026:** if the [S] Jan–Sep 2026 figures are right, China (501k) has moved back above India (432k) into #2. On the measure-F data, India was #2 in 2025.
- **Russia in Phuket vs nationwide:** Russia nationally was flat (−0.1% in Jan–Sep 2026, per UTCC). A Russian decline in Phuket of about −6% [S] would therefore be Phuket-specific; it is plausibly linked to the ministry-flagged "flight cuts on some routes, particularly from Russia" (see §4).
- **Long-stay rental demand:** the condo-rental-relevant long-stay markets (Russia, Kazakhstan, UK, Kuwait and other Gulf) stay 10–14+ nights. Chinese visitors stay shorter but spend more.

### Gaps
- No 2024 Phuket nationality table was found on an opened page.
- No Jan–Oct 2026 Phuket nationality table.
- Israel, South Korea and Germany have no Phuket-level absolute numbers.

---

## 3. Thailand nationwide arrivals 2025 and 2026 YTD vs target; official reasons for the slowdown; 2027 forecasts

### Takeaway
Thailand received 32,974,321 visitors in 2025 (THB 1.53tn) and more than 28.1m from 1 Jan to 28 Nov 2026 (−4.48%, about THB 1.37tn).

The 2026 target went from 36.7m (TAT, January) to 31.5m (November), which is still about 4.5% below 2025.

Official reasons for the slowdown:
- the Middle East war (from 28 Feb 2026), lifting energy prices, costs and fares
- fewer flights, including from China and Russia
- visa uncertainty and border-checkpoint problems
- safety concerns
- competition from Vietnam, Japan and China
- a collapse in the Malaysian (−16%) and South Korean (−25% to −27%) markets

China is the only top-5 market that is growing (+12–15%).

For 2027, TAT targets revenue growth of at least 5% and 11m long-haul arrivals. UTCC forecasts 34m arrivals.

### Cited Findings
- **2025:** 32,974,321 arrivals; THB 1.53tn. Top 5: Malaysia 4,520,856; China 4,473,992; India 2,487,319; Russia 1,898,837; South Korea 1,555,227. [Nation, 6 Jan 2026](https://www.nationthailand.com/news/general/40060860)
- **2026 original target:** TAT targeted 36.7m foreign arrivals: 25.7m short-haul and about 11m long-haul. [same](https://www.nationthailand.com/news/general/40060860)
- **Jan–Sep 2026:** 23.20m (−3.8%, i.e. −916,019). Quarterly contraction widened: Q1 −2.4%, Q2 −4.4%, Q3 −5%; September alone −10.5%. China +15.2% to 3.94m; Russia −0.1%; India −2.5%; Malaysia −15.2%; South Korea −25.4% (UTCC). [Nation, 3 Nov 2026](https://www.nationthailand.com/news/tourism/40073067)
- **Jan–Oct 2026** (MoTS): 25,464,306 (−4.59%); spending THB 1,241,067m (−2.85%). [Nation, 2 Nov 2026](https://www.nationthailand.com/news/40073019); [Nation, 5 Nov 2026](https://www.nationthailand.com/news/tourism/40073122)
  - China 4,244,376 (+12.44%); Malaysia 3,226,484 (−16.34%); India 1,924,417; Russia 1,414,341; South Korea 932,066 (−26.86%).
  - Only China, Taiwan and the US grew among the top 10.
- **1 Jan – 28 Nov 2026:** >28.1m (−4.48%), about THB 1.37tn. [Nation, 30 Nov 2026](https://www.nationthailand.com/news/tourism/40074097)
  - China 4,503,603; Malaysia 3,517,930; India 2,126,287; Russia 1,621,507; South Korea 1,025,944.
  - November was expected at 2.8–2.9m (above the 2.71m forecast), driven by long-haul markets (Europe, the Americas, the Middle East).
  - The week of 22–28 Nov fell 3.12% WoW, attributed to southern flood worries (Malaysians), fewer flights from China, and lower Japanese arrivals.
- **Target revision:** raised from a 31.2m forecast to 31.5m "to support … 3% GDP growth"; TAT aims for 6m across Nov–Dec. The minister said the Middle East war "affected energy prices, raised costs for tourism businesses and put pressure on visitors' spending". [Nation, 18 Nov 2026](https://www.nationthailand.com/news/tourism/40073622)
- **Reasons (UTCC operator survey, n=368)** [Nation, 3 Nov 2026](https://www.nationthailand.com/news/tourism/40073067):
  - External factors (war, Middle East, global economy): 48.1%.
  - Domestic constraints (fewer flights, visa-policy uncertainty, border checkpoints, safety): 25.3%.
  - Competing destinations (Vietnam, China, Japan): 21.7%.
- **Middle East:** arrivals from the region fell about 30% in Jan–May 2026. Saudi arrivals fell almost 40% YoY after attacks at Riyadh's King Khalid airport in October. TAT hopes the region's full-year decline narrows to ≤6%. [Nation, 3 Nov 2026](https://www.nationthailand.com/news/tourism/40073044)
- **Russia flights:** the ministry flagged "reductions in flights on certain routes, particularly from Russia" as a risk (2 Nov 2026). Russian weekly arrivals in 25–31 Oct were +27.19% YoY. [Nation](https://www.nationthailand.com/news/40073019)
- **2027:**
  - TAT: tourism revenue growth of ≥5% under its "Value over Volume" strategy; a 60:40 split of visitors between major and emerging destinations. [Nation, 11 Nov 2026](https://www.nationthailand.com/news/40073373); [TAT, 4 Nov 2026](https://www.tatnews.org/2026/11/tat-unveils-2027-value-over-volume-strategy-at-wtm-london/)
  - TAT long-haul: 11m visitors / THB 730bn in 2027 (about +4%); 2026 long-haul about 10.77m vs a 10.7m target; risks are oil prices, airfares and the Middle East. [Nation, 3 Nov 2026](https://www.nationthailand.com/news/tourism/40073044)
  - UTCC: 34m in 2027 (+7.9%), range 32.57–35.44m, THB 1.63tn. [Nation, 3 Nov 2026](https://www.nationthailand.com/news/tourism/40073067)

#### Table C – Thailand international arrivals (measure N, MoTS)
| Period | Arrivals | YoY | Target / forecast | Source |
|---|---|---|---|---|
| 2019 | ~39.9m [S] | – | – | not verified |
| 2024 | 35.5m | – | – | [BP 24 Feb 2025](https://www.bangkokpost.com/business/general/2966670/phuket-eyes-b500bn-in-revenue-for-2025) |
| 2025 | 32,974,321 | about −7% | (2026 TAT target 36.7m set Jan 2026) | [Nation 6 Jan 2026](https://www.nationthailand.com/news/general/40060860) |
| 2026 Jan–Sep | 23.20m | −3.8% | – | [Nation 3 Nov 2026](https://www.nationthailand.com/news/tourism/40073067) |
| 2026 Jan–Oct | 25,464,306 | −4.59% | – | [Nation 2 Nov 2026](https://www.nationthailand.com/news/40073019) |
| 2026 1 Jan–28 Nov | >28.1m | −4.48% | 31.5m (raised from 31.2m) | [Nation 30 Nov 2026](https://www.nationthailand.com/news/tourism/40074097); [Nation 18 Nov 2026](https://www.nationthailand.com/news/tourism/40073622) |
| 2027 | – | – | UTCC 34m (32.57–35.44m); TAT revenue ≥+5%, long-haul 11m | [Nation](https://www.nationthailand.com/news/tourism/40073067); [Nation](https://www.nationthailand.com/news/tourism/40073044) |

### Inferences
- **Reaching 31.5m:** Thailand needs about 3.4m arrivals from 29 Nov to 31 Dec (about 103k a day). The late-November run-rate was about 94k a day, though the ministry expects a pickup in the third week of December. A landing of about 31.1–31.5m (−4.5% to −5.7%) is likely.
- **Phuket (−1.6%) is outperforming Thailand (−4.5%).** The national decline is concentrated in Malaysia and South Korea, which are weaker in Phuket, while Phuket benefits from China's rebound and new long-haul routes.

### Gaps
- No Bank of Thailand forecast was checked (bot.or.th not opened in this pass); the earlier BoT figures remain unverified.
- No 2019 national figure was found on an opened page.

---

## 4. Phuket International Airport (HKT): passengers and flights 2019, 2024, 2025, 2026 YTD; capacity and expansion; new 2026/27 routes

### Takeaway
On the airport director's calendar-year figures, HKT handled:
- 2024: 17.2m passengers and 103,675 flights.
- 2025: 17.4m passengers (+1.5%) and 106,581 flights (+2.8%), about 96% of the 2019 passenger level and 92% of 2019 flights.

The airport set an all-time daily record on 14 Feb 2026: 393 flights and 71,613 passengers. In December 2026 it is running at more than 300 flights and 60–70k passengers a day.

Capacity limits:
- The single runway is capped at 25 movements an hour; the terminal design capacity is 12.5m.
- Phase 2 (about THB 10bn, +5.5m, to ≥18m) is still in design, with approval sought by 2027.
- The second Andaman airport (Phang Nga, about THB 80bn, 22.5m) has had no 2026 progress found.

No AOT monthly statistics for 2026 could be opened (AOT site 403).

### Cited Findings
- **2025 and 2024** (airport director Monchai Tanod): [BP, 18 Jan 2026](https://www.bangkokpost.com/thailand/general/3177944/phuket-buoyed-by-aviation-tourism-recovery)
  - 2025: 17.4m passengers, "including 6.6 million domestic travellers and 10 million international passengers", up 1.5% from 17.2m in 2024.
  - Flights 2025: 106,581 (48,762 domestic, 57,819 international), +2.8% from 103,675 in 2024.
  - Recovery vs 2019: flights 92.22%, passengers 96.44%.
  - Belavia inaugural Minsk–Phuket flight on 12 Jan 2026 (B28603, 281 passengers).
- **Record day, 14 Feb 2026:** 393 flights and 71,613 passengers (international 247 flights / 48,582 pax; domestic 146 / 23,031). The previous record (2019) was 374 flights and 71,387 pax. [Nation, 24 Feb 2026](https://www.nationthailand.com/news/tourism/40062895)
- **December 2026:** HKT "handled more than 300 incoming and outgoing flights daily, with approximately 60,000–70,000 passengers passing through each day" (deputy governor). [BP, 4 Dec 2026](https://www.bangkokpost.com/thailand/general/3365940/phukets-tourism-take-tops-b400bn-in-first-10-months)
  - Peak-season pressure: up to 400 flights a day with one runway and 25 parking bays. [Nation, 16 Dec 2025](https://www.nationthailand.com/news/tourism/40059868)
- **Disruptions in 2026:**
  - Middle East airspace closures from 28 Feb 2026: 16,062 Phuket passengers affected to 4 Mar. [Nation, 4 Mar 2026](https://www.nationthailand.com/news/general/40063307)
  - Air India Express hard landing closed the runway on 11 Mar 2026; 97 Phuket flights affected. [Nation, 11 Mar 2026](https://www.nationthailand.com/news/general/40063638)
- **Jan–Jul 2025:** 63,007 flights landed at HKT, with flights to Phuket up almost 6% YoY; 7,896 in July. New routes in 2025 included AirAsia Medan, Asiana Seoul (14 a week) and Air France Paris (3 a week). [BP, 2 Sep 2025](https://www.bangkokpost.com/thailand/general/3097177/phuket-is-apple-of-tourists-eye)
- **Capacity and expansion:**
  - Single runway, 25 flights an hour, "at full capacity", cannot be extended. Phase 2 international terminal extension: THB 5.8bn → 18m pax a year, opening 2029–30; the runway cap is unchanged. Andaman airport at Takua Pa (Phang Nga): THB 80bn, 2 runways, 22.5m pax, 43 flights an hour. [Thairath, 29 Jan 2024](https://www.thairath.co.th/money/economics/thai_economics/2758822)
  - Revised AOT roadmap: Phuket Phase 2 about THB 10bn, +5.5m to "at least 18 million", design to complete in 2026, approval sought by 2027. Total AOT six-airport plan about THB 365bn, reaching 180m capacity by 2034. [Nation, 16 May 2026](https://www.nationthailand.com/news/tourism/40066296)
- **New and returning winter 2026/27 routes** (TAT-confirmed):
  - **Virgin Atlantic LHR–HKT:** 3 a week, 18 Oct 2026 – 26 Mar 2027, B787-9 with 258 seats; larger 300+ seat aircraft planned; 9,079 bookings from the campaign. [TAT 19 Oct](https://www.tatnews.org/2026/10/tat-welcomes-virgin-atlantic-inaugural-london-heathrow-phuket-flight/); [TAT 30 Nov](https://www.tatnews.org/2026/11/tat-joins-virgin-atlantic-holidays-to-promote-london-heathrow-phuket-service/)
  - **Kuwait Airways KU407/408:** from 27 Oct 2026, 2 a week, A330-900neo with 278 seats; up to 4 a week from 2 Dec 2026 to 3 Feb 2027. [TAT](https://www.tatnews.org/2026/10/tat-welcomes-kuwait-airways-inaugural-kuwait-phuket-flight/)
  - **Belavia Minsk–Phuket:** scheduled 2 a week from 29 Oct 2026, A330-200 with 281 seats, about 2,248 inbound seats a month. Belarusians use Visa on Arrival (15 days). [TAT](https://www.tatnews.org/2026/10/tat-welcomes-belavias-first-minsk-bangkok-flight-ahead-of-phuket-route-launch/)
  - **GullivAir Sofia–Phuket:** 1 a week from 5/6 Nov 2026, A330-200 with 240 seats. [TAT](https://www.tatnews.org/2026/11/tat-targets-balkan-market-growth-through-new-air-access-and-travel-trade-partnerships/)
  - **Others:** TAT feed titles also list "TransNusa inaugural Bali–Phuket" (9 Sep 2026) and "Vietnam Airlines … Ho Chi Minh City–Phuket flight" (3 Jul 2026). Pages not opened.
- **Russian, Chinese, Indian and Kazakh carriers:** no 2026 schedule was confirmed on an opened page.
  - Russia: only the ministry's warning of flight cuts "particularly from Russia" (Nov 2026). [Nation](https://www.nationthailand.com/news/40073019)
  - China: "a reduction in flights from China" (late Nov 2026) [Nation](https://www.nationthailand.com/news/tourism/40074097); fewer direct flights from China's second-tier cities (2025) [BP](https://www.bangkokpost.com/business/general/3135556/phuket-arrivals-prove-to-be-resilient).
  - Kazakhstan: Air Astana launched Astana–Phuket on 26/27 Oct 2024 and scheduled 624 flights (103,584 seats) to Thailand for Oct 2024 – Mar 2025. [TAT](https://www.tatnews.org/2024/10/tat-welcomes-air-astanas-inaugural-flight-from-astana-to-phuket/)
  - Seen in search summaries only:
    - Air Astana Almaty–Phuket 7 a week (2026) [S]
    - Air India Express Bengaluru–Phuket from 1 Jun 2026 (4 a week, cut to 3 from 2 Aug) [S]
    - about 13 direct India–Phuket flights a day (Jan 2026, Thairath) [S]

#### Table D – HKT airport passengers and flights (measure C, calendar year, airport director / AOT)
| Year | Total pax | International | Domestic | Flights | Source |
|---|---|---|---|---|---|
| 2019 | ≈18.0m (derived; 18.12m [S]) | 10.67m [S] | 7.45m [S] | ≈115,600 (derived) | derived from [BP 18 Jan 2026](https://www.bangkokpost.com/thailand/general/3177944/phuket-buoyed-by-aviation-tourism-recovery) |
| 2023 | 13.98m [S] | 7.72m [S] | 6.26m [S] | n/a | not verified |
| 2024 | **17.2m** | n/a | n/a | **103,675** | [BP 18 Jan 2026](https://www.bangkokpost.com/thailand/general/3177944/phuket-buoyed-by-aviation-tourism-recovery) |
| 2025 | **17.4m** (+1.5%) | "10m" (10.84m [S]) | **6.6m** | **106,581** (int'l 57,819; dom 48,762) | same |
| 2026 YTD | not available (AOT site 403) | – | – | Dec 2026: >300/day; 60–70k pax/day | [BP 4 Dec 2026](https://www.bangkokpost.com/thailand/general/3365940/phukets-tourism-take-tops-b400bn-in-first-10-months) |
| Record day 14 Feb 2026 | 71,613 | 48,582 | 23,031 | 393 | [Nation 24 Feb 2026](https://www.nationthailand.com/news/tourism/40062895) |

Measure E (foreign arrivals via Phuket airport): 2018 5.36m; 2019 5.29m; 2024 5.29m; 2025 >5.41m. [BP 6 Jan 2026](https://www.bangkokpost.com/business/general/3169469/record-phuket-arrivals-fail-to-lift-revenue)

### Inferences
- The director's "6.6m domestic + 10m international" sums to 16.6m, not 17.4m. International was more likely about 10.8m, consistent with the [S] figure of 10.84m. Quote it as "≈10.8m (implied)".
- **International vs domestic recovery:** international ≈10.8m is about 101% of 2019 [S], while domestic 6.6m is about 89%.
- HKT runs about 39% above its 12.5m design capacity. The runway cap (25 an hour) is unchanged even after Phase 2, so growth in peak months must come from larger aircraft and shoulder-season slots.
- **2026 total:** the 60–70k daily throughput in December matches 2025 peak levels, so a 2026 total of about 17–17.5m is plausible. This is an inference with no official YTD figure.

### Gaps
- AOT monthly/fiscal statistics (airportthai.co.th) are blocked (HTTP 403, likely geo-restricted), so there is no Jan–Oct 2026 HKT total and no AOT fiscal-year (Oct–Sep) figures.
- No primary schedule data for Aeroflot, S7, Ural, Azur, IndiGo, Akasa, SCAT, FlyArystan or Chinese carriers.

---

## 5. Foreign residents / long-stay foreigners in Phuket and DTV statistics

### Takeaway
No official count was found on any opened page: not of registered foreign residents in Phuket by nationality, and not of Destination Thailand Visa (DTV) holders. Thai authorities do not appear to publish DTV statistics.

What is documented is the visa framework:
- From 15 Sep 2026, the 60-day exemption is replaced by a 30-day exemption for 60 countries.
- Russia, China and Kazakhstan keep their separate bilateral arrangements.
- Since 1 Oct 2025, buyers of condos worth THB 3m or more, or renters paying THB 85,000 or more a month, can apply for a one-year long-stay visa.

### Cited Findings
- **New visa-exemption framework** (TAT, 1 Sep 2026) [TAT](https://www.tatnews.org/2026/09/thailand-introduces-new-30-day-and-15-day-visa-exemption-rules-from-15-september/):
  - From 15 Sep 2026, the 60-day visa exemption ends; 60 countries and territories get up to 30 days visa-free. They include Australia, Germany, UK, US, Israel, India, Kuwait, Kyrgyzstan, Ukraine, Saudi Arabia, UAE and Qatar.
  - Land-border entries under the exemption are limited to twice per calendar year (Malaysia, Brunei, Indonesia and Singapore exempt).
  - Seychelles and Mauritius: 15 days. Azerbaijan, Belarus and Serbia: Visa on Arrival.
  - "Separate bilateral and related entry arrangements will continue to apply … 90, 30 or 14 days". Russia, China and Kazakhstan are not on the 60-country list.
  - Ministry of Interior announcements were published in the Royal Gazette on 31 Aug 2026; the change was first approved by Cabinet on 21 May 2026.
- **Kazakhstan:** bilateral 30-day visa exemption. [TAT, Oct 2024](https://www.tatnews.org/2024/10/tat-welcomes-air-astanas-inaugural-flight-from-astana-to-phuket/)
- **Property-linked long-stay visa:** since 1 Oct 2025, foreigners who buy a condo worth at least THB 3m, or rent for at least THB 85,000 a month, can apply for a one-year long-stay visa. Phuket tourism operators objected that the threshold is too low. [Bangkok Post Learning](https://www.bangkokpost.com/learning/advanced/3199809/buy-property-get-visa-plan-upsets-phuket-tourism-operators)
- **DTV:** no official count found. The only figure is >35,000 applicants in the first year (to Jul 2025), via IMI Daily / SCMP [S]. Thailand has not published approval or nationality breakdowns, per Scandasia [S].
- **Russian residents:** the earlier note's 15,000–30,000 (up to 60,000) estimates remain unverified [S]. An old Bangkok Post headline ("7,600 Russians seek to extend Phuket stay", 2023) counts stay-extension applicants, not residents [S].

### Inferences
- **Effect on long-stay demand:** the 60→30-day change mainly affects Western long-stayers (UK, Germany, Australia, Israel, Nordics). Russians and Kazakhs were already on 30-day bilateral terms.
  - Long-stay condo demand from Western nationalities will lean more on DTV, retirement and the THB 3m-condo long-stay visa.
  - The THB 3m-condo visa directly links condo purchases to residence.

### Gaps
- No Immigration Bureau or Phuket Immigration statistics on resident foreigners, extensions or 90-day reports by nationality.
- No DTV issuance count (national or Phuket).

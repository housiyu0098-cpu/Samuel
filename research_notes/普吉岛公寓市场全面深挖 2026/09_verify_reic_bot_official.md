# Verification of REIC / BOT official figures: Phuket and national condo transfers, foreign buyers, prices, credit (as of 5 Dec 2026)

> **Method.** The WebFetch tool still failed on every allowed host (DNS "ENOTFOUND", also after a wait and a retry). The shell's HTTPS proxy *could* reach www.reic.or.th, www.bot.or.th and www.thairath.co.th, so the original pages and PDFs were downloaded with curl and read with pdftotext. **All REIC and BOT figures marked "confirmed" below were read in the primary page or PDF itself.** About 40 REIC release pages and PDFs and 4 BOT pages were read.
> **Labels.** [P] = read in the primary REIC/BOT document. [T] = read in the full Thairath article (19 Nov 2026), which quotes REIC data that REIC's own release does not print. [S] = seen only in a search-engine summary. [A] = my arithmetic from [P]/[T] figures.
> **Limitations.** REIC's 2021–2023 provincial tables are charts with no text layer, so Phuket's values for those years could not be read. REIC's 2025–2026 foreign-condo releases (Q4/FY2025, Q1, Q2/H1 2026) contain **no provincial breakdown at all**. Krungsri Research and BOT FET statistics were not reached within the tool budget.

## 1. Verification table (earlier figures vs primary sources)

### Takeaway
Every PhuketX figure is correct. The percentages and rankings are printed in REIC's 16 Nov 2026 release; the baht amounts by nationality appear only in Thairath's full article quoting REIC.

Three corrections matter most:
- **REIC's 2027 forecast in `06_infrastructure_macro.md` is out of date.** The latest forecast (16 Nov) is **320,000 units (−1.5%) and ฿871.2bn (−0.7%)**, not 320,617 units / ฿908.4bn (+3.1%), which was the August forecast.
- **Phuket's 2019 figures are revised to 505 units / ฿2,508m** (previously 519 / 2,596, a preliminary figure).
- **Phuket ranked 3rd by units in 2021, not 6th.**

New primary-source data: a Phuket 2018–2020 series; Q1 2024 (242 / ฿1,353m, confirmed); and full nationality tables for 2025, Q1 2026 and H1 2026.

### Cited Findings

| # | Figure | Where it appeared earlier | Status | Exact primary-source value | Primary URL |
|---|---|---|---|---|---|
| 1 | Russians, national, Q3 2026: ฿1,783m, +49.6%, #2 | 00, 06, PhuketX | **Confirmed** | +49.6% and "moved up to #2 behind China" [P]; ฿1,783m [T] | [REIC PR303 PDF](https://www.reic.or.th/Upload/2026-11-16-reic-press-release-9m-national-housing-market_40910_1794801375_53753.pdf); [Thairath 2973386](https://www.thairath.co.th/money/economics/thai_economics/2973386) |
| 2 | Phuket foreign condo value, Q3 2026: ฿2,436m, +60.4% | 00, 08, PhuketX | **Confirmed** | ฿2,436m, +60.4% YoY; it is a **value** figure [P] | [REIC PR303 PDF](https://www.reic.or.th/Upload/2026-11-16-reic-press-release-9m-national-housing-market_40910_1794801375_53753.pdf) |
| 3 | Russians in Phuket, Q3 2026: ฿1,091m, +80.3% | 00, 06, PhuketX | **Confirmed** | +80.3% [P]; ฿1,091m, "almost half of the province's value" [T] | same two URLs |
| 4 | China, national, Q3 2026: ฿2,920m, −36.1%, still #1 | 00, 06, PhuketX | **Confirmed** | −36.1%, still highest value [P]; ฿2,920m [T] | same |
| 5 | India: ฿669m, +66.6% | 00, PhuketX | **Confirmed** | +66.6% [P]; ฿669m [T] | same |
| 6 | UK: ฿563m, +34.6% | 00, PhuketX | **Confirmed** | +34.6% [P]; ฿563m [T] | same |
| 7 | Chon Buri Russians: ฿514m, +57.3% | 00 | **Confirmed** | +57.3% [P]; ฿514m, now **#1 in Chon Buri**, ahead of Chinese ฿421m (−30.0%) [T] | same |
| 8 | National foreign, Q3 2026: 3,085 units (−19.7%), ฿14,206m (−7.6%); 9M 2026: 9,618 (−12.7%), ฿42,473m (−3.7%) | 00, 08 | **Confirmed** | Exactly as stated [P] | [REIC PR303](https://www.reic.or.th/Activities/PressRelease/303) |
| 9 | Q3 2026: Bangkok ฿7,572m (−19.8%), Chon Buri ฿2,713m (+14.3%) | 08 [S] | **Confirmed**; the "Q3 single quarter" reading in 08 is right | As stated [P] | REIC PR303 PDF |
| 10 | REIC 2027 forecast: −1.5% units, −0.7% value | 00 | **Confirmed** (latest) | 2027F **320,000 units (−1.5%), ฿871,200m (−0.7%)**, assuming the fee-cut measure ends mid-2027 and is not renewed. 2026F **324,800 units (+2.7%), ฿876,900m (+1.4%)** [P] | REIC PR303 PDF |
| 11 | REIC 2026F 323,479 (+2.3%) / ฿880.76bn; 2027F 320,617 (−0.9%) / ฿908.358bn (+3.1%) | 06 (section 14 and table) | **Corrected (superseded)** | These are REIC's **27 Aug 2026 (H1)** forecasts [P], replaced on 16 Nov 2026 by row 10 | [REIC PR287 PDF](https://www.reic.or.th/Upload/2026-08-27-reic-press-release-h1-national-housing-market_23094_1787820478_28404.pdf) |
| 12 | Phuket 2019: 519 units / ฿2,596m, rank 3 | 08 [S] | **Corrected** | REIC's revised table: 2019 **505 units / ฿2,508m**; 2018 476 / ฿2,371m [P] | [REIC PR89 PDF (2020 report, 8 Apr 2021)](https://www.reic.or.th/Upload/PressRelease210408_56576_1617935942_74796.pdf) |
| 13 | Phuket 2020 | 08: not found | **Filled** | **387 units / ฿1,728m**, rank 3; 4.7% of units, 4.6% of value; ฿4.46m per unit [P] | REIC PR89 PDF |
| 14 | Phuket 2021: "possibly rank 6" | 08 [S, unreliable] | **Corrected** | Ranked **3rd by units** (Bangkok 4,213, Chon Buri 2,398, then Phuket, Samut Prakan, Chiang Mai) [P]. Units and value are in a chart image and could not be read | [REIC PR131 PDF](https://www.reic.or.th/Upload/PressRelease220328_508_1648620306_2202.pdf) |
| 15 | Phuket 2022: 637 units / ฿3,001m; 4th by units | 08 [S] | **Rank confirmed; values not readable** | Units top 5: Bangkok 5,260 (45.5%), Chon Buri 3,567, Samut Prakan, **Phuket 4th**, Chiang Mai [P]. 637 / 3,001 remain [S] | [REIC PR171 PDF](https://www.reic.or.th/Upload/REIC-PressRelease-230323-The-situation-of-the-transfer-of-ownership-of-condominium-units-to-foreigners-Q4-2022_654_1712199385_06379.pdf) |
| 16 | Phuket 2023 full year | 08: not found | **Rank only** | **3rd by value** (Bangkok ฿44,250m, 60.5%; Chon Buri ฿18,221m, 24.9%; then Phuket, Chiang Mai, Prachuap) [P]. By units Chon Buri was 1st (5,935) and Bangkok 2nd (5,484). Phuket figures are chart-only | [REIC PR216 PDF](https://www.reic.or.th/Upload/REIC-PressRelease-240403-The-situation-of-the-transfer-of-ownership-of-condominium-units-to-foreigners-Q4-2023-and-2023_921_1712200102_96596.pdf) |
| 17 | Phuket Q1 2024: 242 units / ฿1,353m | 00, 02 | **Confirmed** | 242 units, ฿1,353m [P] | [REIC PR226 PDF](https://www.reic.or.th/Upload/REIC-PressRelease-240624-Report-the-situation-of-the-transfer-of-ownership-of-condominium-units-by-foreigners-Q1-24_665_1719285653_55397.pdf) |
| 18 | Phuket 2024: 1,006 units / ฿5,120m | 00, 08 | **Units unverified; value suspect** | No REIC Q4/FY2024 foreign release exists in REIC's listing. 9M 2024: Phuket 3rd by units and value (text only) [P]. A search summary of Thansettakij lists "Bangkok 5,689, **Chon Buri 5,120**, Phuket 1,006, Chiang Mai 910, Samut Prakan 721" (units) [S]. "฿5,120m for Phuket" may be Chon Buri's unit count carried over. Treat as unverified | [REIC PR249 PDF (9M 2024)](https://www.reic.or.th/Upload/REIC-PressRelease-25018-Report-on-the-situation-of-transfer-of-ownership-of-condominium-units-by-foreigners-Q3-2024_322_1736492874_9262.pdf); [Thansettakij 625065](https://www.thansettakij.com/real-estate/625065) [S] |
| 19 | Phuket 2025: 1,190 units / ฿6.09bn | 00, 08 | **Not found in primary** | REIC's FY2025 foreign release (20 Apr 2026) has no provincial data [P]. The figure is seen only in an ASEAN Now summary, alongside Bangkok 7,029 / ฿35.39bn and Chon Buri 4,164 / ฿11.59bn [S] | [REIC PR274 PDF](https://www.reic.or.th/Upload/PressRelease260420-3_334_1776792811_99197.pdf) |
| 20 | Phuket Q1 2026: 420 units / ~฿2.43bn; Russians 156 / ~฿1,060m | 00, 08 | **Not found in primary** | REIC's Q1 2026 release has no provincial data [P]; secondary only | [REIC PR278 PDF](https://www.reic.or.th/Upload/260616-PressReleaseREIC-Q1-69-01_33354_1781662138_34489.pdf) |
| 21 | Phuket Q2 2026; Phuket Q3 2026 units | 08: not found | **Not published** | Neither the Q2/H1 release nor PR303 gives them [P] | [REIC PR289 PDF](https://www.reic.or.th/Upload/2026-09-11-reic-press-release-foreigner-condo-transfer-q2-h1_98385_1789114680_75513.pdf) |
| 22 | National 2025: 14,899 units / ฿60,920m | 00 | **Confirmed** | 14,899 units (+2.2%), **฿60,921m** (−10.7%); ฿4.1m/unit, 41.3 m² [P] | REIC PR274 PDF |
| 23 | Russia 2025: 1,172 / ฿4.77bn | 00, 08 [S] | **Confirmed** | 1,172 units (+8.6%), ฿4,773m (+30.3%), 3rd by units [P] | REIC PR274 PDF |
| 24 | Q1 2026 national: China 906 / ฿3,493m; Russia 383 / ฿1,665m | 08 [S] | **Confirmed** | China 906 (−38.8%) / ฿3,493m (−42.9%); Russia 383 (+33.0%) / ฿1,665m (+68.7%) [P] | REIC PR278 PDF |
| 25 | H1 2026: 6,533 units (−8.8%); China 1,813 / ฿6,874m; Russia 842 / ฿3,603m (+75.9%); Q2 3,292 units | 08 [S] | **Confirmed** | All as stated [P]. The H1 value of ฿28,267m and Q2 value of ฿14,803m were not re-read (still [S]) | REIC PR289 PDF; REIC PR287 PDF |
| 26 | National 2020: 8,290 / ฿37,740m; 2019: 12,798 / ฿50,610m | 00 | **Confirmed, small revision** | The 2020 report printed 2020 = **8,285 / ฿37,716m** and 2019 = 12,798 / ฿50,610m; the later series gives 8,290 / 37,740 [P] | REIC PR89 PDF |
| 27 | Conflict over "Chinese, Bangkok, −37.5% to ฿1.97bn vs ฿421m −30%" | 06 | **Resolved** | ฿1,966m (−37.x%) = Chinese in **Bangkok**; ฿421m (−30.0%) = Chinese in **Chon Buri** [T] | Thairath 2973386 |
| 28 | REIC EEC condo price index Q3 2026: 104.1 (+0.8% YoY) | 02 | **Confirmed** | 104.1; +0.8% YoY; +1.0% QoQ; released 3 Dec 2026 [P] | [REIC PR307 PDF](https://www.reic.or.th/Upload/Pressreleaseดัชนีราคาห้องชุดในพื้นที่EECQ3-69_62918_1796289582_91829.pdf) |
| 29 | BOT cut 1.25 → 1.00% on 25 Feb 2026, vote 4–2 | 06 | **Confirmed** | "voted 4 to 2 to cut the policy rate by 0.25 percentage point from 1.25 to 1.00 percent" [P] | [BOT MPC 1/2026](https://www.bot.or.th/en/news-and-media/news/mpc/news-20260225-5aG7DDZ1.html) |
| 30 | Latest decision: hold at 1.00% on 28 Oct 2026, unanimous | 06 | **Confirmed** | Unanimous hold at 1.00%; one member absent (BOT News 41/2569) [P] | [BOT MPC 5/2026](https://www.bot.or.th/en/news-and-media/news/mpc/news-20261028-5FWvBPSf.html) |
| 31 | "Inflation expected above the 1–3% target for the rest of 2026" | 06 | **Not supported by the latest BOT text** | MPC 5/2026: headline inflation to **average 2.1% in 2026 and 1.3% in 2027**, rising into early 2027 on energy and El Niño. That average is inside the target band [P] | BOT MPC 5/2026 |
| 32 | 17 Dec 2025 cut, 1.50 → 1.25% | 06 | **Confirmed [S]** | The bot.or.th page title and summary in search results show the cut; the page was not re-read | [BOT MPC 6/2025](https://www.bot.or.th/th/news-and-media/news/mpc/news-20251217-ZJSmv2EY.html) |
| 33 | 100% LTV extended to 30 Jun 2027 | 06 | **Confirmed** | BOT News 19/2569 (14 May 2026): the Financial Institutions Policy Committee extended the LTV relaxation by 1 year, from its 30 Jun 2026 expiry to **30 Jun 2027**. The ceiling is **100%** for housing loans [P]; it applies to contracts from 1 Jul 2026 to 30 Jun 2027 [S, from the same page's summary] | [BOT news 20260514](https://www.bot.or.th/th/news-and-media/news/news-20260514.html) |
| 34 | Household debt/GDP 85.2% (Q2 2026) | 06 | **Not verified on bot.or.th** | Still Reuters-only [S] | — |
| 35 | Krungsri: Phuket total condo transfers 5,317 (2025), 1,435 (Q1 2026) | 00, 08 | **Not verified** | krungsri.com not read | — |
| 36 | BOT GDP view | 06 (NESDC 2.5%) | **New** | BOT (28 Oct 2026): GDP **2.4% in 2026, 2.1% in 2027** [P] | BOT MPC 5/2026 |

### Inferences
- [A] The baht amounts by nationality for Q3 2026 are REIC data relayed by Thairath, not printed in REIC's own release. Cite them as "REIC via Thairath, 19 Nov 2026".
- [A] REIC lowered its 2027 outlook between August and November 2026. The value forecast moved from +3.1% to −0.7% and units from −0.9% to −1.5%. The main stated reason is the assumed mid-2027 end of the fee cut, plus household debt and tight lending.

### Gaps
- Phuket units and values for 2021–2025 and Q1–Q3 2026 (units) were not found in any REIC text. They sit in chart images (2021–2023) or are not published (2024–2026).

## 2. New primary findings: Phuket in the national market (REIC 16 Nov 2026)

### Takeaway
REIC itself singles out Phuket as the only bright spot in the south. In Q3 2026 its condo transfer market (all buyers) grew 32.8%, it took 51% of southern transfer value, and it was the only one of 10 southern provinces with rising transfer value. All this came while national transfers fell 10.1%.

### Cited Findings
- Q3 2026 national housing transfers: **75,860 units (−10.1%), ฿204,372m (−9.6%)**. 9M 2026: **243,525 units (+7.3%), ฿634,212m (+2.7%)**. REIC attributes the Q3 drop to transfers pulled forward into Q2 before the stimulus measure's original expiry. — [REIC PR303 PDF](https://www.reic.or.th/Upload/2026-11-16-reic-press-release-9m-national-housing-market_40910_1794801375_53753.pdf)
- Condos (all buyers), national:
  - Q3 2026: **24,989 units (−6.8%), ฿62,179m (+0.1%)**.
  - 9M 2026: **81,030 units (+12.6%), ฿192,587m (+12.3%)**.
  - Resale condos were **52%** of condo transfer units in 9M 2026. — same
- South region, Q3 2026:
  - Condo transfers **+27.0%**.
  - **Phuket = 51% of southern transfer value**.
  - **Phuket condo market +32.8%** (REIC does not say whether this is units or value).
  - Phuket was **the only one of the 10 southern provinces with higher transfer value** in Q3 2026. — same
- Foreign market, Q3 2026 (REIC): China #1 (−36.1%); Russia #2 (+49.6%); Myanmar −35.1%; India +66.6%; UK +34.6%; **US +30.4%**; **Germany +2.9%**; **Taiwan −50.5%**. — same
- Q3 2026 nationality values and provincial detail (REIC via Thairath, 19 Nov 2026):
  - National: US ฿935m (+30.4%).
  - **Phuket:** Russians ฿1,091m (+80.3%); **Chinese ฿182m (−22.7%)**; **Americans ฿127m (+178.9%)**.
  - **Chon Buri:** Russians ฿514m (+57.3%, #1); Chinese ฿421m (−30.0%); **Germans ฿251m (+70.1%)**.
  - **Bangkok:** Chinese ฿1,966m (−37.x%). — [Thairath 2973386](https://www.thairath.co.th/money/economics/thai_economics/2973386)
- REIC credit forecasts:
  - New individual mortgage lending 2025: **฿563,567m**.
  - 2026F: **฿564,600m (+0.2%)**.
  - 2027F: **฿564,000m (−0.1%)**.
  - The release names high household debt and cautious bank lending as the binding constraint. — REIC PR303 PDF

### Inferences
- [A] Phuket's Q3 2026 foreign value of ฿2,436m splits into Russians ฿1,091m (44.8%), Chinese ฿182m (7.5%), US ฿127m (5.2%) and others about ฿1,036m (42.5%).
- [A] Implied Q3 2025 levels: Phuket about ฿1,519m; Russians in Phuket about ฿605m; Chinese in Phuket about ฿235m.
- [A] By value, Phuket (฿2,436m) is behind Chon Buri (฿2,713m) and Bangkok (฿7,572m); no other province is named. Phuket is therefore 3rd by value. Its rank by units in Q3 2026 is not published.

### Gaps
- REIC's Phuket condo growth of +32.8% is not specified as units or value. No Phuket total (all-buyer) unit counts are in PR303.

## 3. Chart-ready series (primary data)

### Takeaway
Primary data now support a Phuket foreign series for 2018–2020, Q1 2024 and Q3 2026 (value only). They also support national nationality tables for 2025, Q1 2026, H1 2026 and Q3 2026 (value), and the EEC condo price index for Q1 2025–Q3 2026.

### Cited Findings

**Table A. Phuket foreign condo transfers (REIC)**

| Period | Units | Value (฿m) | ฿m/unit | Rank | Status | Source |
|---|---|---|---|---|---|---|
| 2018 | 476 | 2,371 | 4.98 [A] | 3 by value [A] | [P] | [PR89](https://www.reic.or.th/Upload/PressRelease210408_56576_1617935942_74796.pdf) |
| 2019 | 505 | 2,508 | 4.97 [A] | 3 | [P] (revised; preliminary 519 / 2,596 [S]) | PR89 |
| 2020 | 387 | 1,728 | 4.46 | 3 (4.7% of units, 4.6% of value) | [P] | PR89 |
| 2021 | n/a (chart) | n/a | — | 3 by units | [P] rank only | [PR131](https://www.reic.or.th/Upload/PressRelease220328_508_1648620306_2202.pdf) |
| 2022 | 637 [S] | 3,001 [S] | 4.71 | 4 by units [P] | mixed | [PR171](https://www.reic.or.th/Upload/REIC-PressRelease-230323-The-situation-of-the-transfer-of-ownership-of-condominium-units-to-foreigners-Q4-2022_654_1712199385_06379.pdf) |
| 2023 | 686 in 9M [S] | n/a | — | 3 by value [P] | mixed | [PR216](https://www.reic.or.th/Upload/REIC-PressRelease-240403-The-situation-of-the-transfer-of-ownership-of-condominium-units-to-foreigners-Q4-2023-and-2023_921_1712200102_96596.pdf) |
| Q1 2024 | 242 | 1,353 | 5.59 [A] | 4 by units (after Chon Buri 1,521, Bangkok 1,498, Chiang Mai 249) | [P] | [PR226](https://www.reic.or.th/Upload/REIC-PressRelease-240624-Report-the-situation-of-the-transfer-of-ownership-of-condominium-units-by-foreigners-Q1-24_665_1719285653_55397.pdf) |
| 9M 2024 | n/a | n/a | — | 3 by units and value | [P] rank only | [PR249](https://www.reic.or.th/Upload/REIC-PressRelease-25018-Report-on-the-situation-of-transfer-of-ownership-of-condominium-units-by-foreigners-Q3-2024_322_1736492874_9262.pdf) |
| 2024 | 1,006 [S] | 5,120? (suspect) | — | 3 | unverified | — |
| 2025 | 1,190 [S] | 6,090 [S] | 5.12 | 3 [S] | unverified | — |
| Q1 2026 | 420 [S] | ~2,430 [S] | — | — | unverified | — |
| Q3 2026 | n/p | 2,436 (+60.4%) | — | 3 by value [A] | [P] | [PR303](https://www.reic.or.th/Upload/2026-11-16-reic-press-release-9m-national-housing-market_40910_1794801375_53753.pdf) |

Correction to the Q1 2024 rank in 00: in Q1 2024 Chiang Mai (249 units) slightly beat Phuket (242) by units. Phuket was ahead by value (฿1,353m vs ฿574m).

**Table B. National foreign condo transfers by nationality (REIC; units / ฿m / YoY units / YoY value)**

| Nationality | 2025 [P] | Q1 2026 [P] | H1 2026 [P] | Q2 2026 [A] (H1 − Q1) | Q3 2026 value |
|---|---|---|---|---|---|
| China | 4,940 / 18,585 (−12.9% / −30.0%) | 906 / 3,493 (−38.8% / −42.9%) | 1,813 / 6,874 (−23.8% / −27.7%) | 907 / 3,381 | 2,920 (−36.1%) [P %, T ฿] |
| Russia | 1,172 / 4,773 (+8.6% / +30.3%) | 383 / 1,665 (+33.0% / +68.7%) | 842 / 3,603 (+50.4% / +75.9%) | 459 / 1,938 | 1,783 (+49.6%) |
| Myanmar | 1,968 / 6,159 (+41.8% / −12.5%) | 279 / 968 (−36.4% / −39.0%) | 641 / 2,457 (−34.1% / −16.2%) | 362 / 1,489 | n/p (−35.1%) [P] |
| Taiwan | 1,036 / 4,699 (+23.9% / +9.3%) | 136 / 688 | 334 / 1,465 | 198 / 777 | n/p (−50.5%) [P] |
| USA | 537 / 2,810 (−11.8% / −7.2%) | 138 / 685 | 254 / 1,668 (−6.3% / +22.2%) | 116 / 983 | 935 (+30.4%) [T] |
| France | 657 / 2,604 (+26.1% / +16.6%) | 155 / 627 | 291 / 1,211 | 136 / 584 | n/p |
| UK | 476 / 2,298 (+15.0% / +35.2%) | 148 / 570 | 255 / 1,116 (+6.7% / −9.3%) | 107 / 546 | 563 (+34.6%) |
| Germany | 459 / 1,849 (+2.9% / −5.6%) | 135 / 481 | 241 / 954 | 106 / 473 | n/p (+2.9%) [P] |
| India | 237 / 1,645 (−8.8% / +7.7%); highest ฿6.9m/unit, 75.7 m² | 63 / 353 | 128 / 810 (+15.3% / +9.3%) | 65 / 457 | 669 (+66.6%) |
| Australia | not in top 10 | 83 / 381 (+36.1% / +32.4%) | 185 / 814 (+63.7% / +61.0%) | 102 / 433 | n/p |
| Singapore | 269 / 1,284 | — | — | — | — |
| **Total** | **14,899 / 60,921 (+2.2% / −10.7%)** | 3,241 / 13,464 [S] | **6,533 (−8.8%)** / 28,267 [S] | **3,292 units** [P] / 14,803 [S] | **3,085 / 14,206 (−19.7% / −7.6%)** |

Sources: [PR274 (2025)](https://www.reic.or.th/Upload/PressRelease260420-3_334_1776792811_99197.pdf); [PR278 (Q1 2026)](https://www.reic.or.th/Upload/260616-PressReleaseREIC-Q1-69-01_33354_1781662138_34489.pdf); [PR289 (H1 2026)](https://www.reic.or.th/Upload/2026-09-11-reic-press-release-foreigner-condo-transfer-q2-h1_98385_1789114680_75513.pdf); [PR303 (Q3 2026)](https://www.reic.or.th/Upload/2026-11-16-reic-press-release-9m-national-housing-market_40910_1794801375_53753.pdf); [Thairath](https://www.thairath.co.th/money/economics/thai_economics/2973386).

Q4 2025 national: **3,888 units (+9.3%), ฿16,834m (+9.5%)**. Foreigners' share of all condo transfers was **13.4% of units (10.7% a year earlier) and 23.2% of value (19.9%)**. — PR274 [P]

**Table C. National foreign condo totals, early years (REIC PR89, as printed in Apr 2021)**

| Year | Units | ฿m |
|---|---|---|
| 2018 | 13,568 | 57,251 |
| 2019 | 12,798 | 50,610 |
| 2020 | 8,285 | 37,716 |

9M 2024: **11,036 units (+3.1%), ฿51,458m (−1.5%)**. Bangkok 4,269 units, ฿30,528m; Chon Buri 3,976 units, ฿11,021m. — [PR249](https://www.reic.or.th/Upload/REIC-PressRelease-25018-Report-on-the-situation-of-transfer-of-ownership-of-condominium-units-by-foreigners-Q3-2024_322_1736492874_9262.pdf) [P]

**Table D. REIC EEC condo price index (base 2022 = 100), released 3 Dec 2026** — [PR307](https://www.reic.or.th/Upload/Pressreleaseดัชนีราคาห้องชุดในพื้นที่EECQ3-69_62918_1796289582_91829.pdf) [P]

| Series | Q1/25 | Q2/25 | Q3/25 | Q4/25 | Q1/26 | Q2/26 | Q3/26 | YoY Q3/26 |
|---|---|---|---|---|---|---|---|---|
| EEC (3 provinces) | 102.9 | 102.6 | 103.3 | 102.2 | 101.9 | 103.1 | 104.1 | +0.8% |
| Chon Buri | 102.7 | 102.4 | 103.1 | 102.0 | 101.7 | 102.9 | 103.9 | +0.8% to +1.0% (table 0.8%, text 1.0%) |
| Rayong | 112.6 | 111.9 | 112.8 | 111.9 | 112.0 | 111.9 | 111.8 | −0.9% |
| Chachoengsao | 107.1 | 104.0 | 104.1 | 103.8 | 103.8 | 103.8 | 103.8 | −0.3% |

REIC expects the EEC condo index to rise in Q4 2026, especially in Chon Buri, on construction costs, tourism and foreign demand. REIC publishes no Phuket or southern condo price index (none was found among about 300 releases).

**Table E. REIC national housing transfer forecasts**

| Vintage | 2026F units | 2026F ฿m | 2027F units | 2027F ฿m | Source |
|---|---|---|---|---|---|
| 27 Aug 2026 (H1) | 323,479 (+2.3%) | 880,760 (+1.8%) | 320,617 (−0.9%) | 908,358 (+3.1%) | [PR287](https://www.reic.or.th/Upload/2026-08-27-reic-press-release-h1-national-housing-market_23094_1787820478_28404.pdf) |
| **16 Nov 2026 (9M, latest)** | **324,800 (+2.7%)** | **876,900 (+1.4%)** | **320,000 (−1.5%)** | **871,200 (−0.7%)** | [PR303](https://www.reic.or.th/Upload/2026-11-16-reic-press-release-9m-national-housing-market_40910_1794801375_53753.pdf) |

**Table F. BOT policy rate, 2026 (primary)**

| Meeting | Date | Decision | Rate | Source |
|---|---|---|---|---|
| MPC 6/2025 | 17 Dec 2025 | −25 bp | 1.25% | [BOT](https://www.bot.or.th/th/news-and-media/news/mpc/news-20251217-ZJSmv2EY.html) [S] |
| MPC 1/2026 | 25 Feb 2026 | −25 bp (4–2) | 1.00% | [BOT](https://www.bot.or.th/en/news-and-media/news/mpc/news-20260225-5aG7DDZ1.html) [P] |
| MPC 2–4/2026 | 29 Apr, 24 Jun, 26 Aug 2026 | holds | 1.00% | in 06; Aug 26 unanimous per BOT search result [S] |
| MPC 5/2026 | 28 Oct 2026 | hold (unanimous, one absent) | **1.00% (latest)** | [BOT](https://www.bot.or.th/en/news-and-media/news/mpc/news-20261028-5FWvBPSf.html) [P] |

BOT projections (28 Oct 2026): GDP 2.4% (2026) and 2.1% (2027); headline inflation 2.1% (2026) and 1.3% (2027). Credit growth has picked up on large-corporate loans while SME loans still contract. Household debt and weak purchasing power constrain consumption. Foreign arrivals are expected to decline on higher oil prices. [P]

### Inferences
- [A] Phuket's foreign average ticket was flat at about ฿5.0m per unit in 2018–2019, dipped to about ฿4.5m in 2020 (COVID) and rose to about ฿5.6m in Q1 2024. This supports the earlier finding of product upgrading.
- [A] Single-quarter Q2 2026 (H1 minus Q1) shows Russians at 459 units / ฿1,938m, their highest quarter in the series. Q3's ฿1,783m was lower than Q2 but still +49.6% YoY.
- [A] Indians and Americans have the highest tickets (฿6.3–6.9m and ฿5.0–6.6m per unit). That fits Phuket-type resort product better than the Chinese average of ฿3.8m.

### Gaps
- **BOT next MPC meeting date (Dec 2026)** was not confirmed.
- BOT household debt/GDP (latest) was not read on bot.or.th.
- BOT statistics on foreign-currency inflows for condo purchases (FET, Foreign Exchange Transaction form) were not reached. BOT is not known to publish an FET-by-purpose series; this is unconfirmed.
- BOT's housing price index was not checked.
- The REIC Bangkok new-condo price index Q3 2026 PDF (PR300) has no text layer and was not read.
- Krungsri Research's Phuket transfer totals were not verified.

## 4. Krungsri Research and the remaining gaps

### Takeaway
Not verified in this round. Krungsri's Phuket totals (5,317 condo units in 2025; 1,435 in Q1 2026) remain secondary-only. The "foreigners ≈22–29% of Phuket condo units" ratios built on them remain [A] on unverified inputs.

### Cited Findings
- None read on krungsri.com (the tool budget was spent on REIC and BOT primary pages).
- REIC southern-region housing-supply releases exist, with Phuket the largest southern market:
  - H1 2024: 13,218 units for sale worth ฿108,419m; 4,791 newly launched units.
  - H2 2024: 17,627 units for sale worth ฿138,251m (+37.2%).
  - These are supply figures, not transfers. — [REIC PR241 PDF](https://www.reic.or.th/Upload/REIC-PressRelease-240923-Overall-situation-of-the-housing-market-in-the-southern-provinces-H1-2024_65712_1727236362_5537.pdf); [REIC PR259 PDF](https://www.reic.or.th/Upload/REIC-PressRelease-250428-2_86214_1745814868_06398.pdf)

### Inferences
- [A] With REIC's provincial foreign tables absent from the 2025–2026 releases, any Phuket 2024–2025 annual foreign figures cited in the report should carry a "secondary source" note.

### Gaps
- Krungsri Research Phuket notes; Phuket Land Office totals; BOT FET data; Phuket foreign 2021–2023 values (chart images in REIC PDFs, readable only by OCR or rendering); Phuket Q3 2026 foreign units.

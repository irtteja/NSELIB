# Deepak Fertilisers (NSE: DEEPAKFERT / BSE: 500645): 2026 price-move timeline and triggers (1 Jan – 1 Dec 2026)

Data basis and conventions:
- Prices and volumes are NSE EQ-series bhavcopy (unadjusted) from the NSE_BHAV_COPY MCP server (`get_stock_history`). Delivery % comes from NSE `sec_bhavdata_full_DDMMYYYY.csv` archives, e.g. [NSE sec_bhavdata_full 16-Nov-2026](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_16112026.csv). Volumes are **NSE only** and exclude BSE.
- Filings come from the BSE corporate announcements API (scrip 500645), PDFs at `https://www.bseindia.com/xml-data/corpfiling/AttachLive/<file>`. Each filing is cited as [BSE filing <file>](URL) below.
- Typical NSE volume ran about 150k–250k shares a day on quiet days in Sep–Nov 2026. The MCP quarterly averages, which include the spikes, were 323k (Dec–Feb), 645k (Mar–May), 365k (Jun–Aug) and 405k (Sep–Nov).
- DEEPAKFERT is **not** in the NSE F&O segment. It is absent from [NSE fo_mktlots.csv](https://nsearchives.nseindia.com/content/fo/fo_mktlots.csv), so F&O ban-list or F&O-inclusion explanations do not apply.
- Market holidays visible in the data include 20 Oct (no session), 10 Nov (no session) and 24 Nov (no session). **1 Feb 2026 (Sunday, Union Budget) was a special trading session**, confirmed by the NSE delivery file for 01-Feb-2026.

## Q1. Daily closes/volumes on big-move days in 2026 and the news on or just before each day

### Takeaway
Most large moves in Jan–Sep line up with either company results, the 2026 US-Iran war / Strait of Hormuz energy shock and its ceasefire (which hit and then helped an LNG-to-ammonia producer), or a broad market sell-off. Nearly all the big Oct–Nov moves were sector-wide or results-driven, with three notable stock-specific exceptions:
- **19 Oct (−6.6%)**: no identifiable trigger.
- **15 Oct (−4.2%)**: fell *before* the positive ICRA disclosure was filed.
- **16–17 Nov (+7.2%, +6.7%)**: a clear reaction to strong Q2 results plus the ITAT win.

### Event table (NSE close, % change vs previous close, NSE volume, delivery %)

| Date | Close (₹) | Chg | NSE vol | Deliv % | Trigger / context | Status |
|---|---|---|---|---|---|---|
| 31 Dec 2025 (context) | 1,287.1 | +6.5% | 3.22M | – | Before the study window; no trigger checked | Unchecked |
| 20 Jan | 1,145.6 | −4.1% | 256k | – | Nifty −1.38% the same day (broad sell-off). No company filing | Market |
| 29 Jan | 1,114.5 | −4.9% | 830k | 35.2% | **Q3 FY26 results** filed 15:11 (during market hours): Q3 revenue ₹2,830 cr (+10% YoY), EBITDA ₹353 cr (−27%), PAT ₹141 cr (−44%). Board also approved closure and dismantling of the idle 300 TPD methanol plant | Verified (results) |
| 30 Jan | 1,055.8 | −5.3% | 1.91M | 26.4% | Second day of the post-results sell-off; earnings call held 30 Jan | Verified (results follow-through) |
| 1 Feb (Sun, Budget session) | 990.2 | −6.2% | 459k | 39.8% | Union Budget special session. Nifty data for 1 Feb was not in the MCP index history. No company filing | Probable macro (Budget); specific budget item unverified |
| 2 Feb | 969.6 | −2.1% | 579k | – | Subsidiary DMSL ₹3.46 cr income-tax demand disclosed 18:38 (immaterial, after close) | Minor |
| 3 Feb | 1,018.9 | +5.1% | 717k | – | Nifty +2.55% (broad rebound) | Market |
| 9 Feb | 1,078.6 | +8.2% | 984k | 22.7% | No filing found (a 4 Feb filing set an analyst/investor meet schedule; the Q3 transcript was filed 4 Feb). Nifty +0.68% | **Unexplained** |
| 4 Mar | 942.6 | −3.8% | 217k | – | Nifty −1.55%. The Iran war began about this time (Qatar LNG/urea shutdown) | Macro |
| 10 Mar | 979.9 | +5.1% | 690k | – | Nifty +0.97%. No filing | Unexplained / macro |
| 13 Mar | 943.6 | −3.6% | 306k | – | Nifty −2.06% | Market |
| 23 Mar | 872.1 (low 866.4 = 52-wk low) | −4.0% | 291k | 46.9% | Nifty −2.60% (war-driven market sell-off). Separately, a promoter inter-se transfer was pre-disclosed under Reg 10(5) that day (74 lakh shares, 5.86%, from Robust Marketing to SCM Commercial; executed **off-market on 22 Apr**) | Market / macro |
| 24 Mar | 921.1 | +5.6% | 510k | 33.1% | Nifty +1.78% | Market |
| 25 Mar | 999.1 | +8.5% | **6.81M (~20x)** | **7.5%** | Nifty +1.72%. **Equinor LNG supply-agreement novation** to a Singapore subsidiary (0.65 MTPA for 15 years) was filed only at 20:29, *after* the close. BSE then sought a volume clarification on 27 Mar; the company said the move was "market driven" with no pending information | Volume largely unexplained; very low delivery = speculative churn |
| 27 Mar | 950.6 | −4.9% | 826k | 26.8% | Nifty −2.09%. Exchange volume query; company reply "market driven" | Market |
| 30 Mar | 909.0 | −4.4% | 615k | – | Nifty −2.14% | Market |
| 1 Apr | 988.4 | +8.7% | 853k | 20.1% | Nifty +1.56%. ICRA rating action disclosed 12:07: outlook moved from Positive to **Watch with Developing Implications** (negative-leaning), yet the stock rose | Market; rating news contrary |
| 8 Apr | 1,049.3 | +6.6% | 686k | 42.3% | **US-Iran two-week ceasefire** and safe Hormuz passage; fertiliser stocks up to 5%, Deepak listed among gainers; Nifty +3.78% | Verified (macro) |
| 15 Apr | 1,212.2 | **+13.1%** | **4.81M (~15x)** | **8.6%** | NSE sought a "spurt in volume" clarification the same day; the company said there was no pending information and the move was "market driven". Nifty +1.63%. No result or deal filing | **Unexplained** (speculative, low delivery) |
| 11 May | 1,277.8 | −4.8% | 336k | – | Nifty −1.49%. A ₹74.9 cr Maharashtra VAT demand order was disclosed 12 May (collected 11 May) | Market + possibly tax-demand news |
| 19 May | 1,324.5 | +4.1% | 866k | – | No filing | Unexplained |
| 21 May | 1,383.7 | +5.0% | 736k | – | Reg 10(7) SAST promoter filing (08:07) | Unexplained |
| 22 May | 1,473.9 | +6.5% | 2.21M (~5x) | 26.0% | No filing before close (earnings-call notice filed 19:04). Nifty +0.27% | **Unexplained** (pre-results run-up) |
| 28 May | (no NSE session in data) | – | – | – | **Q4 FY26 results** (15:28): Q4 PAT ₹139 cr (−50% YoY), EBITDA ~₹354 cr (−26%); FY26 revenue ₹11,506 cr (+12%). Dividend ₹10 | Results |
| 29 May | 1,410.1 | −2.6% (opened 1,344, about −7%) | 829k | – | Q4 results reaction; Nifty −1.50% | Verified (results) |
| 9 Jun | 1,518.6 | +4.6% | 584k | – | No filing (Kharif-season fertiliser rally reported around 10 Jun) | Sector (probable) |
| 2 Jul | 1,664.3 | +3.7% | 340k | – | New HR President appointment filed after close | Unexplained (sub-threshold) |
| 16 Jul | 1,601.1 | +3.4% | 1.26M (~4x) | – | No filing; board-meeting notice came 17 Jul | Unexplained volume |
| 30 Jul | 1,532.4 | **−5.8%** | 2.06M | 22.9% | **Q1 FY27 results** (13:24, during market hours): revenue ₹3,256 cr (+22%), EBITDA ₹845 cr (+65%, record), PAT ₹490 cr (+101%). The fertiliser segment was weak (segment profit ₹43.85 cr; delayed monsoon, high inputs, low subsidy); TAN volumes −12% YoY (PESO portal disruption). Nifty +0.28% | Verified (results; "sell the news") |
| 31 Jul | 1,552.8 | +1.3% | 1.14M | 28.0% | Earnings call | Results follow-through |
| 4 Aug | 1,599.1 (**intraday high 1,681 = 52-wk high**) | +1.5% | **2.18M (~6x)** | 25.5% | No filing on 4 Aug (newspaper/AGM ad 5 Aug; transcript 6 Aug). The intraday spike to +6.7% faded. Nifty −0.64% | **Unexplained** |
| 3 Sep | 1,355.9 | −4.3% | 816k | 37.6% | AGM held 1 Sep; Senior Management Personnel restructure filed 1 Sep. Peers were **up** (Chambal +1.7%, GNFC +1.8%) and Nifty −0.17% | Stock-specific, unexplained |
| 30 Sep | 1,351.0 | +3.2% | 520k | – | SEBI administrative warning received 15:15 (filed next day). Peers mixed | Unexplained |
| 1 Oct | 1,300.9 | −3.7% | 226k | – | SEBI administrative warning/advisory letter (non-disclosure of investments/guarantees in WOS and of income-tax litigations) filed 16:57, after the close. Sector down that day (Chambal −2.4%, GNFC −2.5%, RCF −2.9%) | Sector; SEBI news came after close |
| 6 Oct | 1,385.6 | **+6.8%** | 875k | 30.0% | GNFC +7.4% (2.29M) the same day; Chambal +1.8%, RCF +2.1%, Paradeep +2.1%; Nifty +0.98%. No company filing | Sector/chemicals (probable) |
| 15 Oct | 1,309.0 | **−4.2%** | 240k | 49.4% | **ICRA: AA- removed from Watch, Positive outlook assigned.** ICRA intimation received 14:49; filed on NSE at 18:44 (after close). It was not in the BSE API listing. Peers were flat/up (Chambal +0.8%, Paradeep +1.5%, Coromandel +1.0%) and Nifty **+1.66%** | **Stock-specific fall with no negative trigger.** The positive news came late in the session or after the close |
| 16 Oct | 1,344.1 | +2.7% | 238k | 40.8% | Probable reaction to the ICRA disclosure | Probable |
| 19 Oct | 1,255.7 | **−6.6%** | **1.21M (~5–6x)** | 33.4% | **No filing.** Peers weak but much less so (GNFC −3.2%, RCF −2.1%, Paradeep −2.0%, Chambal −1.3%, Coromandel +0.7%); Nifty −1.11% | **Unexplained**. Sector/market explains about 1–3 pp; the rest is stock-specific |
| 21 Oct | 1,195.8 | −4.8% | 428k | 42.9% | Sector sell-off: GNFC −4.3%, RCF −3.5%, Paradeep −2.7%; Nifty −0.34% | Sector |
| 23 Oct | 1,136.5 | −3.6% | 266k | – | Broad fertiliser sell-off: Chambal −2.7%, GNFC −3.0%, RCF −3.3%, Paradeep −3.5%, Coromandel −3.3% | Sector |
| 27 Oct | 1,184.5 | +3.7% | 367k | – | New Company Secretary appointed (13:49); new step-down subsidiary incorporated 26 Oct (disclosed 10 Nov) | Unexplained |
| 30 Oct | 1,100.2 | **−6.9%** | 438k | 46.9% | **Peer contagion:** Paradeep Phosphates' Q2 results (board 29 Oct) showed consolidated PAT −64.6%; Paradeep fell −7.6% on 28.7M shares. Chambal −3.2%, RCF −3.3%, GNFC −2.5%, Coromandel −1.4%. Nifty **+0.51%**. No Deepak filing | Sector (probable; peer results) |
| 2 Nov | 1,146.0 | +4.2% | 155k | – | Sector rebound: Chambal +4.1%, RCF +4.7%, Paradeep +4.6%, Coromandel +2.6%; Nifty +1.68% | Sector/market |
| 11 Nov | 1,249.2 | **+6.1%** | 510k (~3x) | 31.3% | **Sector-wide fertiliser rally** after the Diwali holidays: RCF +5.8% on 5.17M (~5x), Coromandel +6.0% (959k, ~5x, intraday +9%), Paradeep +2.8% (5.0M), GNFC +1.9%, Chambal +0.3% (1.6M, ~3.5x); Nifty +0.84%. Deepak's only filing was a step-down subsidiary incorporation on 10 Nov (immaterial). Results date (13 Nov) had been announced 5 Nov | Sector (verified co-movement; the sector catalyst itself was not found) |
| 13 Nov (Fri) | 1,261.8 | +0.3% | 236k | 35.6% | ITAT order received 13:10, but not disclosed until 14 Nov. Board met 18:00–18:12; **Q2 FY27 results** filed 20:42 (after close) | Pre-news |
| 14 Nov (Sat) | – | – | – | – | **ITAT** dismissed the Department's appeals for AY2013-14 to AY2018-19, which involved **disputed taxable income of ₹215 cr** (this is taxable income, *not* a ₹215 cr tax amount). Disclosed 12:19 | Filing |
| 16 Nov | 1,352.8 | **+7.2%** | **3.70M (~15–18x)** | **8.5%** | **Q2 FY27 results**: revenue ₹3,334 cr (+11%), EBITDA ₹750 cr (+62% YoY, −11% QoQ), PAT ₹394 cr (+84% YoY); record H1 PAT ₹884 cr (+93%); net debt down to ₹4,743 cr; net debt/EBITDA 1.5x. Plus the ITAT win. Earnings call held 16 Nov. Peers **fell** (Chambal −3.3%, RCF −2.8%, Paradeep −2.6%); Nifty +0.58% | **Verified, stock-specific.** Very low delivery = heavy intraday/speculative participation |
| 17 Nov | 1,443.7 | **+6.7%** | 2.43M | 15.0% | Follow-through after results and the call; peers flat (Paradeep +3.4%, others ±1%); Nifty +0.38% | Results follow-through |
| 18 Nov | 1,480.5 | +2.5% | 1.19M | 22.9% | Continuation | Momentum |
| 26 Nov | 1,442.3 | +3.9% (intraday about +6.9%) | 900k (~4x) | 22.2% | Only filing was an RTA address change (16:46). Peers mildly up (Paradeep +2.8%, Chambal +1.3%, GNFC +1.1%); Nifty +0.25%. Univest's same-day note found "no company-specific catalyst" | **Unexplained** (outperformed peers by about 2–3 pp) |
| 30 Nov | 1,485.9 | +2.7% | 898k (~4x) | 32.3% | No filing. Nifty **+2.12%** (broad rally). Peers mixed (Coromandel +2.5%, RCF +1.2%, Chambal −2.2%, Paradeep −1.8%) | Mostly market-driven (beta); volume unexplained |
| 1 Dec | 1,519.3 | +2.2% | 582k | 44.8% | No price-relevant filing (newspaper ad on the special window for share transfers). Nifty −0.98% | Stock-specific strength; unexplained |

### Cited Findings
- **Price data:** OHLCV for all dates above comes from NSE bhavcopy via the NSE_BHAV_COPY MCP `get_stock_history` (DEEPAKFERT, Dec 2025–Dec 2026). The 52-week low ₹866.4 was on 23 Mar 2026 and the period high ₹1,681.0 on 4 Aug 2026; the 1 Dec close was ₹1,519.3. Delivery % comes from NSE sec_bhavdata_full files, e.g. [16-Nov-2026](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_16112026.csv), [25-Mar-2026](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_25032026.csv) and [15-Apr-2026](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_15042026.csv).
- **1 Feb 2026 special session:** close ₹990.2 on 458,670 shares, delivery 39.75% — [NSE sec_bhavdata_full 01-Feb-2026](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_01022026.csv).
- **Q3 FY26 results (29 Jan):** revenue ₹2,830 cr (+10%), EBITDA ₹353 cr (−27%), PAT ₹141 cr (−44%) — [BSE filing c698523a (earnings presentation)](https://www.bseindia.com/xml-data/corpfiling/AttachLive/c698523a-a1ec-4bd1-8a71-10fa9f4fe51e.pdf). Methanol plant closure — [BSE filing 5c882772](https://www.bseindia.com/xml-data/corpfiling/AttachLive/5c882772-7473-4324-ad80-a079f380df2d.pdf).
- **CIT(A) relief (8 Jan):** relief on AY2013-14 to AY2018-19 involving disputed taxable income of ₹215 cr — [BSE filing b4dd779b](https://www.bseindia.com/xml-data/corpfiling/AttachLive/b4dd779b-8d70-4815-83b7-7f37cd9fd039.pdf). **Mahadhan penalty relief (14 Jan):** penalties of ₹382.81 cr dropped by CIT(A) — [BSE filing efcb3690](https://www.bseindia.com/xml-data/corpfiling/AttachLive/efcb3690-e9da-44bf-987e-02017ea24b6f.pdf). The stock did not react strongly to either (Jan moves under 2%).
- **Promoter inter-se transfer:** 74 lakh shares (5.86%) moved from Robust Marketing to SCM Commercial. The proposal was filed 23 Mar — [BSE filing 0B51FD11](https://www.bseindia.com/xml-data/corpfiling/AttachLive/0B51FD11_E49D_4430_A30F_2F940A74406D_122017.pdf). The transfer was executed **off-market on 22 Apr 2026** — [BSE filing 3A87107D (Reg 10(6))](https://www.bseindia.com/xml-data/corpfiling/AttachLive/3A87107D_DFF0_4246_926F_4D4A89987007_120543.pdf). Because it was off-market, it does **not** explain the exchange volume spikes on 25 Mar or 15 Apr.
- **Equinor LNG SPA novation** to Deepak Globalchem (Singapore), 0.65 MTPA for 15 years from 2026; filed 25 Mar 20:29 — [BSE filing 3b86a2b6](https://www.bseindia.com/xml-data/corpfiling/AttachLive/3b86a2b6-a573-4a81-980a-0fe18035d29e.pdf).
- **Volume clarifications:** BSE queried volume on 27 Mar and the company replied that the movement was "market driven" with no pending information — [BSE filing 0c8129e8](https://www.bseindia.com/xml-data/corpfiling/AttachLive/0c8129e8-a50e-4caf-b554-1f1339593111.pdf). NSE queried a "spurt in volume" on 15 Apr and got the same reply — [BSE filing d1575d1c](https://www.bseindia.com/xml-data/corpfiling/AttachLive/d1575d1c-53db-4b91-9d7d-ce29057c4279.pdf). BSE queried again on 16 Apr — [BSE filing fdf0e758](https://www.bseindia.com/xml-data/corpfiling/AttachLive/fdf0e758-3990-402d-aa83-a069ffca12d9.pdf).
- **ICRA, 31 Mar 2026:** AA- outlook revised from Positive to Watch with Developing Implications; short-term rating withdrawn. Disclosed 1 Apr 12:07 — [BSE filing 77e1f7ae](https://www.bseindia.com/xml-data/corpfiling/AttachLive/77e1f7ae-69eb-42e5-bc85-cc216ced7b1d.pdf).
- **US-Iran ceasefire (8 Apr 2026):** fertiliser stocks rose up to 5% on the two-week ceasefire and safe Hormuz passage, with Deepak Fertilisers listed among the gainers — [Angel One](https://www.angelone.in/news/stocks/us-iran-ceasefire-boosts-fertiliser-stocks-coromandel-rcf-share-price-lead-gains).
- **Iran-war backdrop (Mar 2026):** QatarEnergy halted LNG and urea output after attacks; Middle East urea export prices rose about 40% to just above $700/t; India's ammonia, urea and gas imports were affected — [Al-Monitor explainer](https://www.al-monitor.com/originals/2026/03/explainer-how-does-iran-war-affect-fertiliser-supplies-prices-and-food-security); [TimesLive explainer, 17 Mar 2026](https://www.timeslive.co.za/news/world/2026-03-17-explainer-how-does-the-iran-war-affect-fertiliser-supplies-prices-and-food-security/).
- **Q4 FY26 results (28 May):** Q4 PAT ₹139 cr (−50%), EBITDA down 26% YoY; FY26 revenue ₹11,506 cr (+12%); impacted by "war led raw material costs escalation" and an ammonia plant turnaround. Dividend ₹10/share — [BSE filing 8e5dada0](https://www.bseindia.com/xml-data/corpfiling/AttachLive/8e5dada0-4d10-40ec-8d38-88529312a4a5.pdf). Media coverage: [Kotak Neo](https://www.kotakneo.com/news/stocks/deepak-fertilisers-q4-fy26-results-pat-falls-revenue-rises/).
- **Crisil, 26–27 May:** AA-/Positive reaffirmed — [BSE filing 115947a0](https://www.bseindia.com/xml-data/corpfiling/AttachLive/115947a0-7450-476a-a371-401c6d559bb5.pdf).
- **Q1 FY27 results (30 Jul, board 11:00–13:15):** revenue ₹3,256 cr (+22%), EBITDA ₹845 cr (+65%), PAT ₹490 cr (+101%); EBITDA margin 26.0%; Equinor LNG supplies commenced; TAN volumes −12% YoY on PESO portal changes — [BSE filing 051625d8](https://www.bseindia.com/xml-data/corpfiling/AttachLive/051625d8-6cdb-4bb4-94d2-651f17185d83.pdf). Shares were down 5.37% at 3:01 PM; the article flagged fertiliser segment profit of ₹43.85 cr (delayed monsoon, high input prices, lower subsidy) but gave no explicit reason for the fall — [Angel One](https://www.angelone.in/news/stocks/deepak-fertilisers-and-petrochemicals-corporation-shares-fall-over-5-after-q1-fy27-earnings-results).
- **SEBI administrative warning/advisory letter** (dated 30 Sep, filed 1 Oct 16:57) for non-disclosure of investments/guarantees to WOS and of income-tax litigations above thresholds — [BSE filing 42477e92](https://www.bseindia.com/xml-data/corpfiling/AttachLive/42477e92-54cf-4081-9c6c-c7112b3d49b1.pdf).
- **ICRA, 15 Oct 2026:** AA- reaffirmed, removed from Watch, Positive outlook assigned. Intimation received about 14:49 on 15 Oct; the NSE filing timestamp in the file name is 18:44 — [NSE filing](https://nsearchives.nseindia.com/corporate/DEEPAKFERT_15102026184436_SE_Intimation_of_Credit_Rating.pdf). The filing did not appear in the BSE announcements API results for 500645.
- **Univest on 21 Oct:** −5.12% intraday (₹1,190 vs ₹1,254.25) and "they do not point to a specific company trigger" — [Univest](https://univest.in/blogs/why-deepak-fertilisers-and-petrochemicals-corporation-share-price-fall-today-2026). This is an aggregator and low-quality source.
- **Paradeep Phosphates Sep-2026 quarter:** consolidated net profit −64.61%, revenue about ₹7,364 cr (+7%), reported 30 Oct — [JM Financial news item](https://www.jmfinancialservices.in/market-news-and-insights/1741554). Board approved the results 29 Oct — [Sharekhan](https://www.sharekhan.com/stock/paradeep-phosphates-ltd). Paradeep's 30 Oct NSE data: −7.6%, 28.7M shares (NSE_BHAV_COPY MCP).
- **Q2 FY27 results (13 Nov; board 18:00–18:12, results filed 20:42):** revenue ₹3,334 cr, EBITDA ₹750 cr (+62% YoY), PAT ₹394 cr (+84%); H1 PAT ₹884 cr (+93%); net debt ₹4,743 cr; net debt/EBITDA 1.5x — [BSE filing 6c62fa51](https://www.bseindia.com/xml-data/corpfiling/AttachLive/6c62fa51-5f54-46cf-9af0-2d135be641cd.pdf).
- **ITAT win:** order received 13 Nov 13:10, disclosed 14 Nov 12:19. ITAT dismissed the Department's appeals for AY2013-14 to AY2018-19 (disputed taxable income ₹215 cr) and allowed the company's appeals for AY2015-16 and AY2016-17 for statistical purposes — [BSE filing d40a77c4](https://www.bseindia.com/xml-data/corpfiling/AttachLive/d40a77c4-2af1-4888-a055-1e401a7ccbc4.pdf).
- **Univest on 26 Nov:** +5.92% intraday (₹1,471.2) with "no company-specific catalyst is established" — [Univest](https://univest.in/blogs/why-deepak-fertilisers-and-petrochemicals-corporation-ltd-share-price-rise-today-2026). This is an aggregator.
- **Late-Nov aggregator data:** a 9–13 Nov gain of 9.18% and late-Nov prices are reported by [MarketsMojo](https://www.marketsmojo.com/news/stocks-in-action/deepak-fertilisers-gains-918-3-key-technical-signals-shaping-the-week-4261842) and [EquityPandit](https://www.equitypandit.com/historical-data/deepakfert). No catalyst was cited.

### Inferences
- **Fall to the 52-week low (23 Mar, ₹866.4):** driven by a market-wide war shock (Nifty −2.6% that day; Nifty fell from about 25,300 in late Jan to about 22,500). That came on top of company-specific earnings weakness: Q3 PAT −44%, a −15% slide on the 29 Jan–1 Feb results-plus-Budget sequence, and investor concern about LNG/ammonia feedstock exposure during the Hormuz disruption. The ICRA watch placement on 31 Mar is consistent with that concern.
- **Climb to ₹1,681 (4 Aug):** a re-rating as the war turned into a pricing tailwind. Ammonia, TAN and nitric realisations rose, Equinor LNG supplies started, and Q1 FY27 EBITDA hit a record. Key legs: the 8 Apr ceasefire rally; the unexplained 15 Apr +13% spike on 4.8M shares; the 19–22 May pre-results run (+16% in four sessions); and June–July momentum.
- **Q1 results day (30 Jul, −5.8% on 2.06M):** most consistent with "sell the news" after a +12% run since mid-June, plus disappointment in the fertiliser segment and TAN volumes. The stock was at an all-time-high zone going in.
- **The 4 Aug high was an intraday spike** (+6.7% intraday, closed +1.5%) on about 6x volume with no filing. This looks like a blow-off top; the stock then fell about 35% to ₹1,100 by 30 Oct.
- **Very low delivery %** on 25 Mar (7.5%), 15 Apr (8.6%) and 16 Nov (8.5%), versus a typical 25–45%, means these volume spikes were mostly intraday/speculative trading rather than institutional accumulation.

### Gaps
- Bulk/block deal records for DEEPAKFERT on spike days (25 Mar, 15 Apr, 22 May, 4 Aug, 19 Oct, 16 Nov, 26 Nov, 30 Nov) could not be retrieved. NSE archives only serve the latest day's [bulk.csv](https://nsearchives.nseindia.com/content/equities/bulk.csv) and block.csv, and the installed `bse` package has no bulk/block-deal method. BSE-side volumes were also not collected.
- The specific Budget (1 Feb) provisions behind the −6.2% special-session fall were not researched.
- Peer daily data was only pulled for Sep–Dec 2026, so peer co-movement for the Jan–Aug moves is not verified (only Nifty).
- No broker notes (target changes, initiations) were found for any date; searches returned only aggregator pages.

## Q2. What explains the "unexplained" days (19 Oct, 30 Oct, 11 Nov, 26 Nov, 30 Nov)?

### Takeaway
Two of the five are largely explained by sector or market co-movement: **30 Oct** (peer-results contagion from Paradeep Phosphates) and **11 Nov** (sector-wide fertiliser rally). **30 Nov** is mostly market beta (Nifty +2.1%). **19 Oct** and **26 Nov** remain stock-specific with no identifiable public trigger. Also, **15 Oct** fell *before* the positive ICRA filing was public, so the ICRA news did not cause it.

### Cited Findings
- **19 Oct (−6.6%, 1.21M shares, delivery 33.4%):** no BSE filing between 6 Oct and 27 Oct — [BSE announcements list, scrip 500645, via `bse` package] (see the filings listed above). Peer moves that day were GNFC −3.2%, RCF −2.1%, Paradeep −2.0%, Chambal −1.3%, Coromandel +0.7%, and Nifty −1.11% (NSE_BHAV_COPY MCP). Deepak's open was 1,330 (−1.0%) and its low 1,230 (−8.5% intraday).
- **30 Oct (−6.9%, 438k, delivery 46.9%):** Paradeep −7.6% on 28.7M shares after its Q2 PAT −64.6% — [JM Financial](https://www.jmfinancialservices.in/market-news-and-insights/1741554). Chambal −3.2%, RCF −3.3%, GNFC −2.5%, Coromandel −1.4%, while Nifty rose +0.51% (NSE_BHAV_COPY MCP). Deepak opened 1,195.4 (+1.1%), so the selling was intraday and consistent with a reaction to the peer results.
- **11 Nov (+6.1%, 510k):** RCF +5.8% on 5.17M (versus about 1.0M average), Coromandel +6.0% on 959k (versus about 200k average; intraday high 2,054), Paradeep +2.8% on 4.98M, GNFC +1.9%, Chambal +0.3% on 1.6M; Nifty +0.84% (NSE_BHAV_COPY MCP). Deepak's only filing was the 10 Nov step-down subsidiary incorporation (Mahadhan Nutritek Solutions) — [BSE filing b01a7245](https://www.bseindia.com/xml-data/corpfiling/AttachLive/b01a7245-21b1-4a0d-bb8e-ac47022f4e86.pdf). The results date (13 Nov) had been disclosed 5 Nov — [BSE filing cbfa2cac](https://www.bseindia.com/xml-data/corpfiling/AttachLive/cbfa2cac-936d-4339-8c26-8cf258415abe.pdf). A web search for a named 11 Nov 2026 fertiliser-sector catalyst found nothing.
- **26 Nov (+3.9%, 900k):** the only filing was an RTA address change — [BSE filing 2154c9a2](https://www.bseindia.com/xml-data/corpfiling/AttachLive/2154c9a2-e6fa-4a50-9270-ccc025f93245.pdf). Paradeep +2.8%, Chambal +1.3%, GNFC +1.1%, RCF +0.4% (on 1.70M, about 2.5x), Coromandel +0.1%, Nifty +0.25%. An aggregator found "no company-specific catalyst" — [Univest](https://univest.in/blogs/why-deepak-fertilisers-and-petrochemicals-corporation-ltd-share-price-rise-today-2026). On 20 Nov the company filed an analyst/investor meet schedule — [BSE filing 97c64602](https://www.bseindia.com/xml-data/corpfiling/AttachLive/97c64602-d711-473f-a8f1-1ee21d979111.pdf). Whether a meeting fell on or around 26 Nov was not checked.
- **30 Nov (+2.7%, 898k):** no filing. Nifty +2.12%; Coromandel +2.5% (483k, about 2.4x), RCF +1.2%, Chambal −2.2%, Paradeep −1.8% (NSE_BHAV_COPY MCP).
- **15 Oct (−4.2%):** ICRA's positive outlook was received 14:49 and filed on NSE at 18:44 — [NSE filing](https://nsearchives.nseindia.com/corporate/DEEPAKFERT_15102026184436_SE_Intimation_of_Credit_Rating.pdf). The stock opened 1,366, high 1,367.4, closed near the low (1,309), on a day Nifty rose +1.66% and peers were flat or up. The next day (16 Oct) it gained +2.7%.

### Inferences
- **19 Oct:** the sector was weak, so roughly 2 pp of the fall is sector beta; the remaining 4–5 pp on about 5–6x volume is unexplained. Possibilities, all **speculation**:
  - an undisclosed block or bulk sale or large fund exit;
  - pre-Diwali (20 Oct holiday) de-risking;
  - market reading of the 1 Oct SEBI warning.

  Bulk/block data is needed to confirm or rule these out.
- **15 Oct:** the stock fell on a strong market day despite news that turned out positive. That points to pre-existing selling pressure (the post-August downtrend). Investors had little or no time to react to the ICRA news within the session.
- **11 Nov:** Deepak moved with the sector, and its +6.1% is in line with RCF and Coromandel. Pre-results positioning (results were due two days later) may have added to it. The sector catalyst itself (for example a subsidy/NBS announcement or post-Diwali buying) is not verified.
- **26 Nov and 30 Nov:** both came on about 900k shares (about 4x normal) in the post-results uptrend. The rally continued to ₹1,519 on 1 Dec, with delivery rising to 44.8% on 1 Dec, which may indicate accumulation. A broker note or institutional buying after the 16–20 Nov results/analyst meets is plausible but **unverified**.

### Gaps
- No bulk/block deal data, broker reports, or same-day media "why is it moving" articles from Moneycontrol, ET, Business Standard or CNBC-TV18 were retrievable for 19 Oct, 26 Nov or 30 Nov.
- No index inclusion/exclusion events (for example Nifty Midcap/Smallcap rebalancing or MSCI) were found. The MSCI November review effective date (typically end-November) could be relevant to 26 and 30 Nov but was not checked.
- The sector catalyst for 11 Nov was not identified.

## Q3. Did the stock move with peers (Chambal, GNFC, RCF, Coromandel, Paradeep) or the Nifty?

### Takeaway
In Sep–Nov 2026, Deepak moved **with the sector** on 1 Oct, 6 Oct (with GNFC), 21 Oct, 23 Oct, 30 Oct, 2 Nov and 11 Nov. It moved **against or independently of peers** on 3 Sep, 15 Oct, 19 Oct (amplified), 16–17 Nov (results; peers fell) and 26 Nov (outperformed). Over the full Sep–Nov window Deepak (+7.2%) sharply outperformed Chambal (−11.8%), GNFC (−21.7%), RCF (−8.3%) and Paradeep (−11.6%), and roughly matched Coromandel (+2.2%), almost entirely because of the post-Q2 re-rating.

### Cited Findings (daily % change, from NSE_BHAV_COPY MCP)

| Date | DEEPAKFERT | Chambal | GNFC | RCF | Coromandel | Paradeep | Nifty 50 |
|---|---|---|---|---|---|---|---|
| 3 Sep | −4.3 | +1.7 | +1.8 | +0.5 | +0.9 | −1.7 | −0.17 |
| 1 Oct | −3.7 | −2.4 | −2.5 | −2.9 | +0.3 | −2.0 | −0.88 |
| 6 Oct | +6.8 | +1.8 | +7.4 | +2.1 | −0.7 | +2.1 | +0.98 |
| 15 Oct | −4.2 | +0.8 | −1.1 | −0.7 | +1.0 | +1.5 | +1.66 |
| 19 Oct | −6.6 | −1.3 | −3.2 | −2.1 | +0.7 | −2.0 | −1.11 |
| 21 Oct | −4.8 | −0.6 | −4.3 | −3.5 | +1.2 | −2.7 | −0.34 |
| 23 Oct | −3.6 | −2.7 | −3.0 | −3.3 | −3.3 | −3.5 | −0.39 |
| 30 Oct | −6.9 | −3.2 | −2.5 | −3.3 | −1.4 | −7.6 | +0.51 |
| 2 Nov | +4.2 | +4.1 | +1.3 | +4.7 | +2.6 | +4.6 | +1.68 |
| 11 Nov | +6.1 | +0.3 | +1.9 | +5.8 | +6.0 | +2.8 | +0.84 |
| 16 Nov | +7.2 | −3.3 | +0.2 | −2.8 | +0.7 | −2.6 | +0.58 |
| 17 Nov | +6.7 | +0.4 | −0.4 | +1.1 | +0.3 | +3.4 | +0.38 |
| 26 Nov | +3.9 | +1.3 | +1.1 | +0.4 | +0.1 | +2.8 | +0.25 |
| 30 Nov | +2.7 | −2.2 | −0.8 | +1.2 | +2.5 | −1.8 | +2.12 |

- Sep 2–Dec 1 returns: DEEPAKFERT +7.24%, CHAMBLFERT −11.78%, GNFC −21.67%, RCF −8.32%, COROMANDEL +2.2%, PARADEEP −11.55% (NSE_BHAV_COPY MCP `get_stock_history` summaries).
- Nifty 50 daily % for the Jan–Aug big-move days (MCP `get_index_history`):

  | Date | Nifty 50 |
  |---|---|
  | 20 Jan | −1.38 |
  | 29 Jan | +0.30 |
  | 30 Jan | −0.39 |
  | 3 Feb | +2.55 |
  | 9 Feb | +0.68 |
  | 23 Mar | −2.60 |
  | 25 Mar | +1.72 |
  | 27 Mar | −2.09 |
  | 30 Mar | −2.14 |
  | 1 Apr | +1.56 |
  | 8 Apr | +3.78 |
  | 15 Apr | +1.63 |
  | 22 May | +0.27 |
  | 29 May | −1.50 |
  | 30 Jul | +0.28 |
  | 4 Aug | −0.64 |

### Inferences
- The October drawdown (₹1,398 on 12 Oct to ₹1,100 on 30 Oct, −21%) was partly sector-wide; GNFC, RCF and Paradeep all fell 10–15% over that period. Deepak's high beta to the sector and two stock-specific down days (15 Oct, 19 Oct) made its fall larger.
- In March–April, Deepak's big moves (−4% to +13%) were 2–5x the Nifty's same-day moves in the same direction. That fits a high-beta stock caught in war-driven macro swings, with energy and feedstock sensitivity adding to it.
- The November recovery (₹1,100 to ₹1,519, +38%) was mostly **stock-specific**. Peers were flat to down over 13 Nov–1 Dec, while Deepak re-rated on Q2/H1 results, the ITAT win and the deleveraging (net debt/EBITDA 1.5x).

### Gaps
- Jan–Aug peer co-movement was not quantified (only Nifty); peer history for those months was not pulled.
- No intraday data was available to tell whether the 15 Oct decline happened before or after the 14:49 ICRA receipt.

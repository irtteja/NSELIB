# Earnings Growth and Earnings Quality: Nifty 500, Q2 FY27 (Jul–Sep 2026), as of 1 Dec 2026

Scope note: all figures are **reported** results for the quarter ended 30 Sep 2026 unless marked **(estimate)**. Brokerage figures come from secondary press write-ups (Business Today, Lapaas Voice, FreePressJournal) or a brokerage PDF (ICICI Direct Index Outlook, Nov 2026; SMIFS Post-Earnings Review, 21 Nov 2026). The aggregates use different universes and definitions (reported vs adjusted PAT, with or without OMCs), so compare them only within the same source.

Local data: the per-stock fields ROE, OPM and NPM come from BSE `equityMetaInfo`, as stored in the scratchpad file `/tmp/claude-0/-home-user-NSELIB/c9bec216-bd0e-5b3c-96ca-282aa41b5511/scratchpad/work/n500.json`. NPM and OPM are BSE's standalone latest-period values; ROE is BSE's figure. Both are labelled "BSE meta (local data)" below. I tried to pull a per-stock BSE `resultsSnapshot` for all 501 names. It gives only standalone figures for Sep-26, Jun-26 and FY26, with no year-ago quarter, so it cannot give YoY growth. BSE also throttled the requests: the pull stalled after about 50 names and I stopped it. **Per-stock YoY growth and surprise figures were therefore not computed from primary data.**

## Q1: Aggregate Nifty 500 / Nifty 50 Q2 FY27 PAT growth YoY and vs expectations; which sectors drove or dragged it?

### Takeaway
Q2 FY27 was the strongest earnings quarter in about 3–4 years. Nifty 500 PAT grew **+32% YoY** (MOFSL; +30% ex-OMCs). Nifty 50 PAT grew **+26–27% YoY**, ahead of the ~24% expected. The gains were concentrated in commodities (metals, oil & gas) and lenders. Consumer, IT, pharma and cement lagged, and the share of companies beating estimates fell from the previous quarter.

### Cited Findings
**Aggregates**
- MOFSL, Nifty 500 Q2 FY27: sales +25%, EBITDA +24% and PAT +32% YoY. Ex-OMCs: sales +23%, EBITDA +23%, PAT +30%. H1 FY27 PAT ex-OMCs +27%. MOFSL calls it the strongest quarter since FY22 and the strongest in 12 quarters. Over half of Nifty 500 companies grew earnings >15%, and 4% reported losses — [Business Today, 24 Nov 2026](https://www.businesstoday.in/markets/stocks/story/nifty-500-companies-log-strongest-earnings-growth-in-12-quarters-pat-jumps-32-in-q2-mofsl-569206-2026-11-24)
- MOFSL, Nifty 50: PAT +27% YoY against its estimate of 24%, the highest in 17 quarters. MOFSL coverage universe, actual vs estimate: sales +25% vs 19%, EBITDA +23% vs 17%, PAT +32% vs 21%, PAT ex-OMC +30% vs 24% — [Lapaas Voice, 16 Nov 2026, citing MOFSL](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades)
- Early read: 35 Nifty companies that had reported by 31 Oct grew earnings 22% YoY against MOFSL's 20% estimate — [CNBC-TV18 via TradingView, 2 Nov 2026](https://www.tradingview.com/news/cnbctv:7030d62b3094b:0/)
- ICICI Direct (Capitaline data), Nifty 50: sales ₹21,89,936 cr (+21.7% YoY, +4.9% QoQ); adjusted PAT ₹2,40,770 cr against ₹1,91,024 cr (+26.0% YoY, +1.3% QoQ), a 12-quarter high. Financials: adjusted PAT ₹85,395 cr (+16.2% YoY, −2.4% QoQ). Non-financials: ₹1,55,375 cr (+32.2% YoY) — [ICICI Direct Index Outlook, Nov 2026 (PDF)](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- ICICI Direct, all listed companies: PAT +31% YoY, or +29% ex-OMCs. This is the fifth straight double-digit quarter: Q2FY26 12%, Q3FY26 18%, Q4FY26 15%, Q1FY27 25%, Q2FY27 31% — [ICICI Direct, Nov 2026](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- HDFC Securities (~275 companies): revenue +25%, PAT +29%. Ex-commodities: revenue +20%, PAT +20%. Ex-commodities and lenders: revenue +21%, PAT +13%. Aggregate earnings beat estimates by 12.6% — [FreePressJournal, 25 Nov 2026](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates)
- Broad samples: ETIG (3,568 companies) net profit +26.2% and revenue +22.6% YoY. Business Today (359 companies) PAT +24.3% (vs +8.8% in Q1) and revenue +21.5% (vs +17.9%). State OMCs swung from a ~₹13,600 cr combined loss in Q1 to a ~₹12,700 cr profit in Q2. Margin ex-oil and ex-banks was 14.4%, down from 15.3% QoQ. Raw-material cost growth was 35% (46.5% in Q1) — [NewsBytes/ETIG](https://www.newsbytesapp.com/news/business/corporate-india-posts-262-september-quarter-profit-surge-revenue-rises/tldr); [The Reader](https://thereader.ai/news/market/crude-above-100-weaker-rupee-rising-costs-how-india-inc-delivered-24-profit-growth-6b08d7bee69cabde5b3a9624) (snippets via search; Business Today article 26 Nov 2026 was 403-blocked)

**Beats and misses**
- MOFSL: 42% of companies beat PAT estimates and 26% missed (roughly 32% in line). Beat rates by size: large 42%, mid 37%, small 45% — [Lapaas Voice/MOFSL](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades)
- HDFC Securities: 47% beat PAT estimates, down from 57% in Q1 FY27. The beats were driven by energy, metals, lending financials and power. Autos fell short of profit expectations — [FreePressJournal, 25 Nov 2026](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates); [ANI](https://aninews.in/news/business/only-47-of-companies-beat-earnings-estimates-in-q2fy27-despite-strong-profit-growth-report20261125121159/)

**Sector drivers and drags (Nifty 500, MOFSL PAT YoY)**
- Metals +76% (largest contributor), Oil & Gas +61%, Utilities +46%, Cement +43%, Autos +34%, Capital Goods +28%, NBFC-lending +21%, Banks +20%, Financials +20%, Healthcare +13%, Technology +10%, Consumer +2%. Every sector except EMS grew. Metals, O&G and Financials made up ~68% of incremental Nifty 500 growth — [Business Today/MOFSL](https://www.businesstoday.in/markets/stocks/story/nifty-500-companies-log-strongest-earnings-growth-in-12-quarters-pat-jumps-32-in-q2-mofsl-569206-2026-11-24)
- Nifty 50 contribution: BFSI, metals, O&G and autos made up 77% of incremental growth. Reliance, ONGC, Tata Motors PV, JSW Steel and SBI together made up 46%. Drags: Maruti Suzuki, ITC, Dr Reddy's, Cipla and Jio Financial — [Lapaas Voice/MOFSL](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades)
- Nifty 50 ex-financials, ICICI Direct sector PAT (₹ cr, Sep-26 vs Sep-25, YoY):

| Sector | Q2FY27 PAT | Q2FY26 PAT | YoY | QoQ | Sales YoY |
|---|---|---|---|---|---|
| Auto | 12,409 | 7,027 | +76.6% | −14.9% | +31.6% |
| Oil & Gas | 42,373 | 28,950 | +46.4% | +29.2% | +28.2% |
| Metals | 22,555 | 14,157 | +59.3% | −8.7% | +23.9% |
| Telecom | 9,004 | 6,792 | +32.6% | +6.9% | +16.7% |
| Capital goods | 5,202 | 3,926 | +32.5% | +26.2% | +15.8% |
| Power | 10,896 | 8,633 | +26.2% | +5.6% | +17.5% |
| IT | 28,425 | 25,723 | +10.5% | +2.6% | +11.5% |
| FMCG | 8,463 | 8,826 | −4.1% | +3.2% | +10.7% |
| Pharma | 5,638 | 6,791 | −17.0% | +8.7% | +8.3% |
| Aggregate ex-fin | 1,55,375 | 1,17,564 | +32.2% | +3.4% | +24.1% |
— [ICICI Direct, Nov 2026](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- ICICI Direct: OMC gross refining margins (GRMs) averaged ~$18.9/bbl in Q2FY27 against ~$4/bbl in Q2FY26 (Singapore benchmark context) — [ICICI Direct, Nov 2026](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- Listed banks' adjusted net profit was +20% YoY at ₹1.13 trillion. Cement makers' net profit was −42.5% YoY in a Business Standard sample, the worst in eight quarters. This conflicts with MOFSL's +43% for cement in the Nifty 500; the universes and base effects probably differ, so treat cement as **unresolved** — [search snippet: niftytriggers substack / Business Standard](https://niftytriggers.substack.com/p/banks-q2-fy27-overview); [Business Standard, 24 Nov 2026](https://www.business-standard.com/specials/news/automotive-to-fmcg-india-inc-s-earnings-charge-puts-bulls-back-in-saddle-126112401212_1.html) (403 on fetch; figures from search summary)

### Inferences
- Headline growth is "low quality" in composition. Commodity and price-driven sectors (metals realisations, OMC/refining margins at ~$18.9/bbl GRM) and lenders produced ~68–79% of the incremental profit. Ex-commodities and lenders, HDFC Sec's sample grew PAT only ~13%, which is the better proxy for core earnings momentum.
- The beat rate (42–47%) fell even as aggregate growth surprised. A few heavyweights (Reliance, ONGC, JSW Steel, SBI, Tata Motors PV) drove the aggregate beat, so breadth was weaker than the headline.
- Nifty 50 financials grew only +16% (adjusted), and QoQ PAT fell −2.4%. The sources tie this to NIM pressure.

### Gaps
- No Nifty 500 PAT growth or beat/miss figures from Kotak Institutional Equities, Nuvama or Nomura were found. The Jefferies figure was found only as a headline.
- The Business Standard ~3,000-company analysis and BS sector article could not be fetched (403), so its sector split is unverified.
- Cement: the sources conflict (+43% vs −42.5%) and this is unresolved.

## Q2: How did midcaps and smallcaps' earnings compare with large caps?

### Takeaway
Brokerages disagree on how the size segments ranked. Every source shows broad-based growth of over 20% across segments in Q2 FY27, but the leader depends on the source. MOFSL and ICICI Direct have smallcaps leading (+32–44%). HDFC Sec has midcaps leading (+30.6%) and smallcaps trailing (+19.8%). Midcap 150 growth (~22–26%) lagged large caps in MOFSL's cut.

### Cited Findings
- MOFSL (ex-OMC), PAT YoY: Smallcap +34%, Largecap +31%, Midcap +26%, Nifty 100 +34%, Nifty Midcap 150 +24% — [Business Today, 24 Nov 2026](https://www.businesstoday.in/markets/stocks/story/nifty-500-companies-log-strongest-earnings-growth-in-12-quarters-pat-jumps-32-in-q2-mofsl-569206-2026-11-24)
- MOFSL, actual vs estimate: Large +31% vs 24%, Mid +22% vs 20%, Small +32% vs 29%. The smallcap figure comes off a low base (+6% in Q2FY26). Beat rates: large 42%, mid 37%, small 45% — [Lapaas Voice/MOFSL, 16 Nov 2026](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades)
- ICICI Direct: Midcaps revenue +22% and PAT +23% YoY. Smallcaps revenue +23% and PAT +44% YoY. Nifty 50 adjusted PAT +26% — [ICICI Direct, Nov 2026](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- HDFC Securities: Mid-cap +30.6%, Large-cap +29.6%, Small-cap +19.8% — [FreePressJournal, 25 Nov 2026](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates)
- Quality by segment, BSE meta (local data, n500.json, medians): Nifty 50 ROE 19.1%, OPM 24.4%, NPM 16.2%, trailing PE 31.3. Next 50 ROE 22.9%, OPM 19.6%, NPM 12.4%, PE 34.6. Midcap 150 ROE 19.2%, OPM 24.4%, NPM 14.2%, PE 35.3. Smallcap 250 ROE 15.9%, OPM 19.3%, NPM 10.8%, PE 30.6 — local data, BSE `equityMetaInfo`, as of 30 Nov 2026
- Share of constituents with ROE <10% (BSE meta, local data): Nifty 50 9/47, Next 50 7/47, Midcap 150 30/137, Smallcap 250 67/222 (~30%). ROE >20%: 22/47, 25/47, 61/137, 79/222. Constituents with negative NPM (BSE latest period): Nifty 50 1, Next 50 2, Midcap 150 1, Smallcap 250 14 — local data
- Price reaction (local data, 3-month median return to 30 Nov 2026): Nifty 50 +4.2%, Next 50 −2.8%, Midcap 150 −3.0%, Smallcap 250 −6.5% — local data, n500.json

### Inferences
- Smallcap headline growth is base-driven and concentrated. It rose +32–44% off a +6% base, while HDFC Sec's sample shows only +19.8%. Smallcaps also carry the weakest quality profile: ~30% of the segment has ROE <10%, and 14 of the 18 loss-makers in the index are there. Over 3 months the market rewarded large caps (+4.2%) over smallcaps (−6.5%) despite the reported growth.
- Midcap 150 grew in line with or slightly below large caps (+22–26% vs +26–31%) but trades at the highest median PE (35.3x). That leaves less room for growth to re-rate the segment.

### Gaps
- The sources do not split results by the exact NSE Nifty Next 50, Midcap 150 and Smallcap 250 constituent lists, except MOFSL's Midcap 150 (+24%). Universes differ by brokerage.
- I could not compute size-segment aggregates from primary filings because the BSE snapshot gives no year-ago quarter and the pull was throttled.

## Q3: Consensus FY27/FY28 EPS revisions for Nifty 50 / broader market (Oct–Nov 2026 season)

### Takeaway
Revisions were mildly positive. MOFSL raised Nifty EPS by about +1% for FY27 (to ~₹1,243–1,247) and +1.4–1.6% for FY28 (to ~₹1,427–1,428). ICICI Direct kept its numbers broadly unchanged. Breadth of revisions was close to neutral: upgrades outnumbered downgrades only slightly (MOFSL 119 vs 104; Jefferies 50% vs 41%). H2 FY27 growth is expected to slow sharply.

### Cited Findings
- MOFSL Nifty EPS **(estimates)**: FY27 raised 0.9% to ₹1,243 and FY28 raised 1.4% to ₹1,427 (from ₹1,406). Another write-up gives FY27 +1.1% to ₹1,247 and FY28 +1.6% to ₹1,428; the two figures may come from different report versions — [Lapaas Voice, 16 Nov 2026](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades); [Whalesbook](https://www.whalesbook.com/news/English/brokerage-reports/Motilal-Oswal-Upgrades-Nifty-EPS-Forecast-to-indian-rupee1247-for-FY27/6ae8aba44fc30694db585045)
- MOFSL coverage: 119 companies upgraded by >3% and 104 downgraded by >3% (about 1.1x). FY28 upgrade drivers: Reliance, HDFC Bank, ICICI Bank, Axis Bank, Kotak Bank. FY27 cuts: Eternal, InterGlobe Aviation, Maruti Suzuki, Coal India — [search summary of CNBC-TV18/Whalesbook/Lapaas](https://www.tradingview.com/news/cnbctv:7030d62b3094b:0/)
- MOFSL H2 FY27 growth outlook **(estimates)**: Nifty +18%, MOFSL universe +11%, universe ex-OMCs +20%. H1 FY27 was +22% for Nifty and the universe — [Lapaas Voice/MOFSL](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades)
- ICICI Direct Nifty EPS **(estimates)**: FY26 ₹1,040, FY27E ₹1,220 (+17.3%), FY28E ₹1,400 (+14.7%), which is a 16% CAGR over FY26–28E. Post-Q2 changes: about +1% for FY27E and unchanged for FY28E. The Nifty target of 28,000 is 20x FY28E. Sector EPS: BFSI ₹462→548→631 (16.8% CAGR), O&G ₹117→144→148, FMCG ₹49→49→56, Power ₹42→42→46 — [ICICI Direct, Nov 2026](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- Jefferies: of 105 companies tracked, 50% had FY27 upgrades, 41% downgrades and 9% no change — [FreePressJournal search summary](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates)
- HDFC Securities: upgrades in lending financials, energy, metals, power, IT and chemicals; marginal downgrades in autos, insurance, cement, home improvement and real estate — [FreePressJournal, 25 Nov 2026](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates)
- Macro risks cited: crude could go above $100/bbl, CPI was 6.1% in Oct 2026, and repo hikes raise funding costs — [ICICI Direct, Nov 2026](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf); [FreePressJournal](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates)

### Inferences
- A big beat at the PAT level (+27% vs 24%) moved FY27 EPS by only about +1%. The analysts appear to treat the commodity and OMC windfall as transitory. MOFSL's H2 universe growth of 11% falls to 20% ex-OMCs, which implies OMC profits normalise or reverse.
- The consensus FY28 Nifty EPS cluster is ₹1,400–1,430 **(estimate)**, a ~15% growth path from FY27.

### Gaps
- No Bloomberg or Refinitiv consensus figures were found; all figures are individual brokerage estimates. Kotak Institutional Equities, Nuvama and Nomura revisions were not found.
- No broader-market (midcap/smallcap index) EPS revision figures were found.

## Q4: Biggest positive and negative surprises; loss-making constituents

### Takeaway
Named large-cap growth drivers were Reliance, ONGC, Tata Motors PV, JSW Steel and SBI. Named drags and cuts were Maruti, ITC, Dr Reddy's, Cipla, Jio Financial, Eternal, InterGlobe Aviation and Coal India. By BSE's latest-period NPM, 18 of the 501 constituents are loss-making, and 14 of them are in the Smallcap 250. The largest names among them are IndiGo (Nifty 50), Vodafone Idea and Vedanta (Next 50), and Lupin (Midcap 150).

### Cited Findings
- Positive contributors: Reliance, ONGC, Tata Motors PV, JSW Steel and SBI made up 46% of incremental Nifty earnings. Reliance standalone Q2 FY27: revenue ₹1,74,668 cr against ₹1,66,013 cr in Q1 (+5.2% QoQ), net profit ₹15,354 cr against ₹13,272 cr (+15.7% QoQ), OPM 15.05% vs 14.24% — [Lapaas Voice/MOFSL](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades); BSE `resultsSnapshot(500325)`, pulled 1 Dec 2026 (standalone)
- Negative drags: Maruti Suzuki, ITC, Dr Reddy's, Cipla and Jio Financial Services. FY27 estimate cuts: Eternal, InterGlobe Aviation, Maruti Suzuki, Coal India — [Lapaas Voice/MOFSL](https://lapaasvoice.com/nifty-profit-growth-hits-17-quarter-high-at-27-as-earnings-upgrades-outpace-downgrades)
- Sterlite Technologies (STLTECH): profit rose from ~₹4 cr to ₹517 cr, off a low base. STLTECH is also the Nifty 500's best one-year price performer at +514.5% (local data) — [5paisa via search summary](https://www.5paisa.com/blog/q2-fy27-results-5-nifty-500-stocks-fastest-profit-growth); local n500 aggregates
- SMIFS company-level examples **(versus SMIFS estimates)**:
  - Steel Strips Wheels: EBITDA/adjusted PAT beat by ~21%/24%.
  - A hospital name (Noida turnaround): revenue +33.6% YoY, a 12.6% beat. EBITDA beat by 22.4% with margin of 25.2% (+418 bps). Adjusted PAT beat by 26.4%.
  - A UK-consolidating hospital: revenue +73%, adjusted PAT beat by 29.7%, margin −501 bps.
  - A large pharma (lenalidomide erosion, US −8.2% YoY): adjusted PAT missed by 5.1%.
  - A hospital chain with new-hospital ramp-up: adjusted PAT 14.8% below estimate (−3.0% YoY).
  - SMIFS often does not name the company in its text and much of its coverage is outside the Nifty 500, so the report-writer should not attribute these without checking.
  - [SMIFS Post-Earnings Review, 21 Nov 2026 (PDF)](https://smifs.com/uploads/Q2_FY_27_Post_Earnings_Review_SMIFS_Institutional_Research_decd6ff8a1.pdf)
- Loss-makers by BSE latest-period NPM (local data, BSE meta; segment, NPM %, ROE %):
  - Nifty 50: INDIGO −8.8%, ROE −120 (negative equity effect).
  - Next 50: IDEA −50.8%, ROE −39.0; VEDL −1.9% (likely an exceptional item, since ROE is 18.6 and trailing PE is 3.1).
  - Midcap 150: LUPIN −0.17% (likely a one-off, since ROE is 25.4).
  - Smallcap 250: PFOCUS −223%, OLAELEC −68.8%, TEJASNET −51.3%, URBANCO −51.0%, VEDPOWER −24.5%, TTML −19.1%, SIGNATURE −12.7%, RPOWER −8.5%, AMBER −7.2%, ITI −6.6%, EIDPARRY −2.6%, TEGA −1.1%, DEVYANI −0.9%, VISL −0.3%.
  - Local data; BSE NPM is standalone, so a consolidated result can differ (for example a subsidiary-heavy EIDPARRY, or VEDL's standalone vs consolidated entity).
- Other negative-ROE constituents (BSE meta): SAMMAANCAP −36.3, SWIGGY −10.7, RHIM −10.2, CROMPTON −5.7 — local data
- MOFSL: 4% of Nifty 500 companies reported losses in Q2 FY27, about 20 companies, which matches the 18 found in local data — [Business Today/MOFSL](https://www.businesstoday.in/markets/stocks/story/nifty-500-companies-log-strongest-earnings-growth-in-12-quarters-pat-jumps-32-in-q2-mofsl-569206-2026-11-24)

### Inferences
- The IndiGo loss and estimate cuts are consistent with crude above $100 and a weaker rupee hurting airlines. This is an inference; no IndiGo Q2 figures were fetched.
- Loss-makers cluster in new-age and consumer-tech (OLAELEC, URBANCO, SWIGGY by ROE), telecom (IDEA, TTML, TEJASNET), and legacy-power and turnaround names (RPOWER, VEDPOWER, PFOCUS).

### Gaps
- I found no ranked list of the largest PAT surprises vs consensus for Nifty 500 names. Per-stock YoY growth could not be computed because BSE `resultsSnapshot` lacks a year-ago column and the bulk pull was throttled.
- IndiGo, Maruti, ITC, Dr Reddy's and Cipla Q2 figures were not retrieved individually.

## Q5: Sector margin and operating trends

### Takeaway
- Margin expansion came from commodities (metals margin +280 bps, OMC GRMs).
- Input-cost inflation squeezed gross margins in staples, cement, capital goods, autos and pharma.
- Bank NIMs compressed even as credit growth stayed strong (~18–19%).
- IT growth stayed low single-digit constant currency (CC) for Tier-1 players, while mid-tier names grew strongly.

### Cited Findings
- Nifty 500 ex-financials EBITDA margin was 17.4% (+20 bps YoY). 10 of 19 non-financial sectors expanded margins. Metals margin was 20.5% (+280 bps), the sharpest gain — [Business Today/MOFSL](https://www.businesstoday.in/markets/stocks/story/nifty-500-companies-log-strongest-earnings-growth-in-12-quarters-pat-jumps-32-in-q2-mofsl-569206-2026-11-24)
- Margin pressure from input costs in consumer staples, cement, capital goods, infrastructure, autos and pharma — [FreePressJournal/HDFC Sec](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates)
- **Banks**: credit growth was ~18–19%, led by corporate revival and MSME. Q2 NIMs were under pressure from FCNR(B) deposit mobilisation and surplus liquidity. ICICI Direct expects NIMs to recover in H2 FY27 and sees a further repo hike adding ~14–15 bps to industry NIM. Credit costs are benign — [ICICI Direct, Nov 2026](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf). ICICI Bank NIM was 4.18% in Q2FY27, against 4.30% YoY and 4.36% QoQ. IDBI Bank NIM was 4.11% (+40 bps YoY) — [search summary: Business Standard, 19 Oct 2026](https://www.business-standard.com/markets/news/icici-bank-shares-gain-1-after-q2-results-brokerages-remain-bullish-126101900131_1.html)
- **NBFC**: broad-based AUM growth, MFI collections recovering, margins resilient on lower funding costs. Risks: repo-hike repricing and drought-hit rural pockets — [ICICI Direct](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- **IT**, YoY CC growth in Q2FY27:
  - Tier-1: TechM +7.2%, LTM +5.1%, TCS +2.8%, HCLTech +2.6%, Infosys +1.5%.
  - Tier-2: Persistent +20.8%, Coforge +40.1% in USD (Encora consolidation), FSL +12.3%, KPIT +0.2%.
  - AI revenue: Infosys AI is 10.5% of revenue (+29% QoQ); TCS AI annualised revenue is ~US$3.1bn (~10% of the mix, +19% QoQ); HCLTech Advanced AI US$219 mn (+28.4% QoQ CC).
  - Nifty IT PAT +10.5% YoY.
  - [ICICI Direct](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- **FMCG**: food, alcobev and paints posted double-digit revenue growth. Volume growth improved sequentially, but gross margins fell YoY on crude-derivative inputs, cushioned by lower ad spends. Nifty FMCG PAT was −4.1% YoY on sales +10.7% — [ICICI Direct](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf). Page Industries volume was ~+5.5% YoY (H1 ~5.6%) against a double-digit guidance — [SMIFS, 21 Nov 2026](https://smifs.com/uploads/Q2_FY_27_Post_Earnings_Review_SMIFS_Institutional_Research_decd6ff8a1.pdf)
- **Autos**: industry volumes were ~+20% YoY on GST 2.0 tailwinds. Gross margins took a ~100–150 bps QoQ hit, offset by operating leverage. Domestic CV volumes were +29% YoY. EV penetration hit ~11% in 2Ws and 8% in PVs. Nifty auto PAT +76.6% YoY but −14.9% QoQ. HDFC Sec says autos missed profit estimates — [ICICI Direct](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf); [FreePressJournal](https://www.freepressjournal.in/business/india-inc-delivers-stellar-29-profit-growth-in-q2-fy27-why-did-only-47-of-companies-beat-estimates)
- **Pharma**: the top 6 (Sun, Lupin, Cipla, DRL, Zydus, Torrent) grew revenue ~12% YoY to ₹52,610 cr. India grew +16% and ex-US +22%, while the US was flat (+1%) on the Revlimid base. EBITDA fell ~12% to ₹11,676 cr, a margin of ~22% — [ICICI Direct](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- **Capital goods**: equipment makers' average revenue/EBITDA/PAT grew +21.6%/+20.1%/+22.6%. EPC results were mixed — [ICICI Direct](https://mailcontent.icicidirect.com/mailcontent/idirect_%20indexoutlook_nov26.pdf)
- **Cement**: JK Cement revenue +21.7% to ₹3,733 cr, but PAT only +6.3% to ₹169 cr. The sector PAT signal is conflicting (see Q1) — [search summary, itechguides](https://www.itechguides.com/q2-results-today-live-kotak-mahindra-bank-au-small-finance-bank-idfc-first-bank-jk-cement-netweb-tech-castrol-india-kajaria-ceramics-and-bharat-coking-coal-reported-q2-fy27-results/)
- **Hospitals and diagnostics**: strong. Examples are diagnostic margin of 44.1% (+355 bps) and test volumes +16.5% — [SMIFS](https://smifs.com/uploads/Q2_FY_27_Post_Earnings_Review_SMIFS_Institutional_Research_decd6ff8a1.pdf)
- **Earnings-quality markers**, BSE meta (local data, sector medians across Nifty 500 NSE industries):

| Industry | ROE | OPM | NPM |
|---|---|---|---|
| IT | 25.8% | 24.8% | 16.1% |
| FMCG | 21.6% | 13.3% | 6.8% |
| Capital Goods | 20.0% | 16.5% | 10.8% |
| Metals | 20.0% | 23.5% | 13.2% |
| Financials | 19.5% | — | 19.4% |
| Healthcare | 18.4% | 31.5% | 17.2% |
| Auto | 17.7% | 15.5% | 7.6% |
| Telecom | 17.0% | 38.5% | 6.8% |
| Oil & Gas | 16.5% | 15.3% | 10.1% |
| Chemicals | 13.5% | 23.4% | 12.4% |
| Consumer Services | 10.3% | — | — |
| Power | 10.2% | — | — |
| Realty | 7.0% | — | — |
| Construction Materials (cement) | 5.8% | — | 4.0% |

  Local data, n500.json. Some BSE ROE values are implausible (HINDZINC 270%, TATACAP 131%), so use medians only.
- Other-income dependence: SMIFS repeatedly cites "lower other income" behind PAT misses in autos and auto-ancillaries, and "higher other income" behind PAT beats, even where EBITDA beat — [SMIFS](https://smifs.com/uploads/Q2_FY_27_Post_Earnings_Review_SMIFS_Institutional_Research_decd6ff8a1.pdf). Business Today also says lower interest costs outside BFSI and O&G, and revenue outgrowing payroll, helped PAT — [search summary, Business Today 26 Nov 2026](https://www.businesstoday.in/latest/corporate/story/india-incs-earnings-rebound-are-companies-cutting-costs-or-passing-inflation-on-to-consumers-569778-2026-11-26)

### Inferences
- Operating margins barely moved (+20 bps ex-financials) while PAT grew faster than EBITDA (32% vs 24%). Below-EBITDA items (lower interest, other income, OMC inventory gains) therefore contributed meaningfully, which is a quality caveat.
- Bank NIM compression combined with a repo hike suggests financials' earnings growth (+16–20%) will lag in H2 unless NIMs recover as ICICI Direct expects **(estimate)**.

### Gaps
- No aggregate data was found for cash conversion (CFO/EBITDA), cement realisations per tonne, metals realisations, GNPA trends or IT deal TCV for Q2 FY27.
- One-offs and exceptional items were not quantified at the aggregate level.

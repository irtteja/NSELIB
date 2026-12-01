# Nifty 500 and Constituents: Valuation vs History (as of 30 Nov 2026)

**Primary data and method.** The index-level history comes from NSE's daily indices bhavcopy, `https://nsearchives.nseindia.com/content/indices/ind_close_all_DDMMYYYY.csv`. Each file gives the P/E, P/B and dividend yield for every NSE index. I downloaded the last trading day of each month from Jan 2016 to Nov 2026: 131 month-end files, with none missing. The 30-Nov-2026 file matches the factsheet exactly (Nifty 500 P/E 22.79, P/B 3.42, DY 1.17).
- "5Y" means the 60 month-ends from Dec 2021 to Nov 2026. "10Y" means the 120 month-ends from Dec 2016 to Nov 2026.
- A percentile is the share of month-ends with a value below the current one.
- Per-stock P/Es come from NSE's `content/equities/peDetail/PE_DDMMYY.csv` archive. The archive returned HTTP 404 for every Nov month-end from 2019 to 2023. It is available only for 29-Nov-2024, 28-Nov-2025 and 30-Nov-2026.
- Scripts and data are in `/tmp/claude-0/-home-user-NSELIB/c9bec216-bd0e-5b3c-96ca-282aa41b5511/scratchpad/val/` (`series.json` and `scripts/`).

Source links used below:
- IND = [NSE indices bhavcopy archive, e.g. 30-Nov-2026](https://nsearchives.nseindia.com/content/indices/ind_close_all_30112026.csv)
- PEF = [NSE peDetail archive, e.g. 30-Nov-2026](https://nsearchives.nseindia.com/content/equities/peDetail/PE_301126.csv)

**Caveat on the 10-year window.** The 10Y figures are biased upward by two things:
- **Covid-era earnings collapse.** Trailing P/Es spiked in FY20–FY21: Nifty 50 reached 39.65 in Feb 2021, Midcap 150 reached 348x, and Smallcap 250 reached 121.7x.
- **A possible methodology break.** I believe, but have not verified this session, that NSE Indices moved from standalone to consolidated EPS around 2021. The data show the Nifty 50 P/E falling steadily from 33.2 (Mar 2021) to 23.4 (Nov 2021) as earnings recovered.

The 5Y window and medians are the cleaner comparison.

---

## 1. Trailing P/E, P/B, DY of Nifty 500 / 50 / Midcap 150 / Smallcap 250 vs 5Y/10Y averages and percentiles

### Takeaway
Large caps look cheap against their own history: Nifty 50 and Nifty 500 trailing P/E sits at about the 30th–35th percentile of 5Y and about the 17th–18th of 10Y, and P/B at about the 10th percentile of 5Y. Midcap 150 is near its 5Y median. Smallcap 250 is the outlier: its P/E of 32.5x is at the 82nd percentile of 5Y, well above its 5Y average of 27.2x, while its P/B is only around the median. That points to weak smallcap earnings rather than price froth.

### Cited Findings
Summary table, with all values computed from IND (month-end series):

| Index (30-Nov-2026) | P/E now | 5Y avg / median | 5Y pctile | 10Y avg / median | 10Y pctile | P/B now | 5Y avg (pctile) | 10Y avg (pctile) | DY now | 5Y avg (pctile) | 10Y avg (pctile) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Nifty 500 | 22.79 | 23.52 / 23.48 | 35 | 27.16 / 25.92 | 18 | 3.42 | 3.87 (10) | 3.63 (36) | 1.17 | 1.20 (47) | 1.18 (52) |
| Nifty 50 | 21.30 | 21.71 / 21.79 | 32 | 24.56 / 23.15 | 17 | 3.21 | 3.78 (10) | 3.68 (12) | 1.31 | 1.30 (60) | 1.26 (69) |
| Midcap 150 | 28.60 | 30.88 / 29.30 | 45 | 40.56* / 33.44 | 31 | 4.04 | 4.27 (40) | 3.66 (70) | 0.91 | 0.91 (57) | 0.94 (49) |
| Smallcap 250 | 32.54 | 27.19 / 28.80 | 82 | 43.16* / 32.29 | 51 | 3.47 | 3.56 (42) | 2.89 (66) | 0.74 | 0.89 (25) | 0.93 (32) |

\*Distorted by Covid-era losses. For example, the Midcap 150 P/E was 137x in Nov 2020. Use the median.

Supporting points:
- **Nov 2026 values for all four indices**: Nifty 50 at 21.3 / 3.21 / 1.31, Nifty 500 at 22.79 / 3.42 / 1.17, Midcap 150 at 28.6 / 4.04 / 0.91 and Smallcap 250 at 32.54 / 3.47 / 0.74 (P/E / P/B / DY) — [IND](https://nsearchives.nseindia.com/content/indices/ind_close_all_30112026.csv)
- **5Y ranges (Dec 2021–Nov 2026)**:
  - Nifty 500 P/E from 20.05 to 27.87 (interquartile 22.30–24.48).
  - Nifty 50 P/E from 19.30 to 24.26 (interquartile 20.74–22.62).
  - Midcap 150 from 22.75 to 45.66.
  - Smallcap 250 from 16.94 to 35.52.

  Source: computed from IND.
- **Nov-end trailing P/E history, 2016→2026** (from IND):

  | Index | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | Nifty 50 | 21.6 | 26.2 | 26.3 | 28.1 | 35.7 | 23.4 | 22.5 | 21.5 | 22.2 | 22.8 | 21.3 |
  | Nifty 500 | 25.1 | 31.4 | 29.6 | 29.8 | 40.6 | 24.7 | 23.4 | 22.7 | 25.8 | 24.5 | 22.8 |
  | Midcap 150 | 32.5 | 53.4 | 40.1 | 28.0 | 137.4 | 29.5 | 26.3 | 24.9 | 42.0 | 33.4 | 28.6 |
  | Smallcap 250 | n/a | 89.6 | 43.1 | 63.8 | 42.5 | 29.3 | 19.1 | 25.6 | 34.1 | 29.2 | 32.5 |
- **Low point in Oct 2026**: on 30-Oct-2026 the Nifty 50 P/E was 19.30, the lowest month-end since at least Apr 2021, with Nifty 500 at 21.0 and Midcap 150 at 26.27. November then rallied: Nifty 50 rose from 23,053 to 26,151 (+13.4%) and Nifty 500 from 21,896 to 24,390 (+11.4%) — computed from IND ([Oct file](https://nsearchives.nseindia.com/content/indices/ind_close_all_30102026.csv))
- **Broader indices** (P/E now vs 5Y median, with percentile), from IND:
  - Nifty 100: 20.62 vs 22.00 (17th).
  - Nifty Next 50: 17.93 vs 22.19 (3rd; 10Y 2nd).
  - Nifty Midcap 100: 28.28 vs 29.33 (45th).
  - Nifty Smallcap 100: 35.04 vs 29.36 (93rd).
  - Nifty Microcap 250: 24.59 vs 28.52 (15th).
  - Nifty500 Equal Weight: 26.20 vs 28.80 (17th, history since 2024).
  - Nifty Total Market: 22.86 vs 23.54 (32nd).
- **Sibli Research, 31-Oct-2026**: Nifty trailing P/E 20.70 (23.83 a year earlier) and CAPE 27.85 (35.07 a year earlier). No November reading had been published by 1 Dec — [Siblis Research](https://siblisresearch.com/data/cape-ratio-india-nifty/)

### Inferences
- Large-cap P/B is near decade lows: Nifty 50 at the 12th percentile of 10Y, and 3.21 vs a 5Y average of 3.78. Since P/E is only modestly below average, this implies ROE has compressed somewhat. Banks, IT and FMCG, which are de-rated in P/B, dominate the large-cap index.
- The broad market is "cheap vs own 5Y history" mostly because of large caps. Nifty 500 P/E is 22.8 against a 5Y median of 23.5, a discount of about 3%. It is not deep value, but it is clearly below the 2017–2020 and 2024 regimes.
- **Smallcap 250 divergence.** P/E is at the 82nd percentile of 5Y, P/B at the 42nd, and dividend yield at the 25th. This combination is consistent with an earnings decline in smallcaps: P/E rose from 26.1 (Feb 2026) to 34.5 (Sep 2026) while the index level rose only about 12% over that period. Smallcaps are the segment where valuation is stretched relative to history.

### Gaps
- I could not get niftyindices.com's P/E history endpoint (`getpepbHistoricaldataDBtoString`) to work: it returned "error processing the request". The NSE bhavcopy archive is an equivalent official source.
- I did not verify the exact date of the standalone-to-consolidated EPS change. A pre-2021 vs post-2021 comparison should be treated as approximate.

---

## 2. Forward 12M P/E of Nifty 50 vs long-term average (brokerage estimates)

### Takeaway
I found no brokerage forward P/E dated November 2026. The latest readings, from Jul–Oct 2026, put the Nifty at about 17.2–18.9x 12M forward, roughly 10–15% below the long-period average of about 20.8–21x (MOFSL basis). The 30-Oct-2026 Sibli reading was 18.29x. After November's ~13% rally, the forward P/E is probably back to around 20–21x, near the long-period average, but that is my inference.

### Cited Findings
- **MOFSL forward P/E readings in 2026**:
  - Start of 2026: 21.2x 12M forward vs an LPA of 20.8x — [Business Standard (Jan 2026)](https://www.business-standard.com/markets/news/earnings-revival-to-drive-indian-equities-in-cy26-airtel-icici-top-picks-126010200114_1.html)
  - Early Apr 2026 (after an ~11% monthly fall): 17.7x, a 15% discount to the LPA of 20.9x — [Business Today, 2-Apr-2026](https://www.businesstoday.in/amp/markets/stocks/story/what-buffett-indicator-beer-ratio-em-peer-comparison-suggest-for-market-direction-523677-2026-04-02)
  - Jul 2026: 18.8x, about 10% below the 10-year average of 21x — [Motilal Oswal PWM Alpha Strategist, Jul 2026](https://www.motilaloswalpwm.com/DownloadReport.ashx?type=1&file=1085856889-21-July-2026-Alpha+Strategist+Magazine+-+Jul%2726.pdf)
  - Aug 2026: 18.9x, 10% below the historical average of 21.0x — [MOPWM Alpha Book, Aug 2026](https://www.motilaloswalpwm.com/DownloadReport.ashx?type=1&file=1567849716-20-August-2026-Alpha+Book+Aug%2726+-AS.pdf)
- **Sibli Research, 31-Oct-2026**: forward P/E 18.29, against 22.26 on 31-Oct-2025 — [Siblis Research](https://siblisresearch.com/data/cape-ratio-india-nifty/)
- **Multibagg**: Nifty 50 at 17.2x 12M forward vs a 5-year average of 19.2x. Undated, but appears to be from 2026 — [Multibagg](https://www.multibagg.ai/market-pulse/articles/nifty-valuation-five-year-average-cmwathoxz004x2qo6hmwonlih)
- **MSCI India forward P/E** (via The Economic Times, as reported):
  - About 18.5x as of about 26-Oct-2026, the lowest since May 2020.
  - The 10-year average is 19.7x.
  - The peak was 24.54x in Sep 2024, and it was about 22.5x at the start of 2026.

  Source: [Lapaas Voice summarising ET](https://lapaasvoice.com/india-stock-valuations-hit-6-year-low-but-equities-remain-expensive-compared-with-emerging-markets)
- **Older long-term averages for context**: 16.2x LTA ([Angel One](https://www.angelone.in/news/market-updates/understanding-nifty50s-historical-valuation)) and an 18.4x 10-yr average in 2022 ([Business Standard](https://business-standard.com/article/markets/nifty-trades-higher-than-expected-india-s-valuation-gets-less-attractive-120112900854_1.html)). The averaging windows differ.

### Inferences
- **Estimated forward P/E after November.** From 30-Oct to 30-Nov-2026 the Nifty 50 price rose 13.4% (IND). If forward EPS stayed roughly unchanged, 18.29 × 1.134 ≈ 20.7x 12M forward. That is close to MOFSL's LPA of about 21x. The October discount has largely closed.
- **Implied earnings growth.** Trailing 21.3x vs an estimated forward ~20.7x implies only about 3% forward EPS growth. Alternatively, the brokerage forward EPS may have been cut, consistent with "earnings downgrade" commentary in 2026. Treat the forward estimate with caution.

### Gaps
- I found no Nov-2026 Motilal Oswal "Bulls & Bears", Kotak or Jefferies forward-P/E print. Search results reached Aug 2026 (MOFSL) and Oct 2026 (Sibli/ET).

---

## 3. Equity risk premium: earnings yield minus 10Y G-sec yield vs history

### Takeaway
India's 10Y G-sec traded at about 7.1–7.35% in Nov 2026. That is near a 3-year high after reaching 7.45% on 21-Oct-2026, amid RBI tightening expectations. The Nifty 50 trailing earnings yield is 4.69%, giving a yield gap of about -2.6pp; for the Nifty 500 (EY 4.39%) it is about -2.9pp. On a forward basis (Oct EY about 5.5%) the gap is about -1.8pp. Equities are therefore cheap against their own P/E history but less attractive against bonds than in 2021–25, because bond yields rose.

### Cited Findings
- **10Y G-sec yield in Nov 2026**: 7.12% on 6-Nov, the lowest since late September; about 7.15% around 10-Nov; about 7.28–7.34% around 17-Nov, as domestic inflation accelerated. Bank of Baroda expected a 7.25–7.35% range for November — [Trading Economics (17-Nov)](https://tradingeconomics.com/india/government-bond-yield/news/601827), [Trading Economics](https://tradingeconomics.com/india/government-bond-yield/news/601020), [Swarajya](https://swarajyamag.com/news-brief/indian-10-year-bond-yields-slide-to-715-as-oil-prices-retreat-from-recent-highs)
- **October peak**: about 7.45% on 21-Oct-2026, the highest since Mar 2023, on expectations of further RBI rate hikes — [Trading Economics](https://tradingeconomics.com/india/government-bond-yield/news/593713)
- **Trailing earnings yield (1/PE)** from IND:

  | Index | Now | 5Y avg | Since Apr-2021 avg | 10Y avg | 10Y range |
  |---|---|---|---|---|---|
  | Nifty 50 | 4.69% | 4.62% | 4.51% | 4.17% | 2.52–5.18% |
  | Nifty 500 | 4.39% | 4.27% | — | 3.79% | — |
- **Axis Securities BEER ratio (bond yield / earnings yield), Apr 2026**: "just over 1.1" vs a long-term average of 1.2, with the 10Y at about 7% — [Business Today](https://www.businesstoday.in/amp/markets/stocks/story/what-buffett-indicator-beer-ratio-em-peer-comparison-suggest-for-market-direction-523677-2026-04-02). This is likely on forward earnings; the methodology was not stated.
- **Historical reference points**:
  - A 15-year average gap of 103 bps (2022 article) — [Business Standard (2022)](https://business-standard.com/article/markets/widening-earnings-bond-yield-gap-may-weigh-on-stock-market-performance-122060601237_1.html)
  - Nomura put the spread at -1.4% in Jun 2025 and called it "within a comfortable band" — per search summary of [Business Standard](https://www.business-standard.com/amp/markets/news/nomura-raises-nifty-march-2026-target-to-26-140-on-supportive-macros-125060200141_1.html)

### Inferences
Computations use a 10Y yield of 7.3%:
- **Nifty 50 trailing**: EY 4.69% − 7.30% = −2.61pp. BEER = 7.30 / 4.69 = 1.56.
- **Nifty 500 trailing**: EY 4.39% − 7.30% = −2.91pp. BEER = 1.66.
- **Nifty 50 forward (Sibli Oct, 18.29x)**: EY 5.47% − 7.30% = −1.83pp. BEER = 1.33.
- **Forward after the Nov rally (est. ~20.7x)**: EY 4.83% − 7.30% ≈ −2.5pp. BEER ≈ 1.51.
- **Comparison with history.** Each of these is wider (worse for equities) than Nomura's −1.4% in mid-2025 and Axis's BEER of 1.1–1.2. On the cited history, the equity–bond yield gap is about average to unfavourable even though P/E multiples are below average. The driver is the 2026 rise in G-sec yields, not equity multiples.

### Gaps
- I did not obtain a month-end 10Y G-sec yield series for 2016–2026 from RBI, FBIL or CCIL. The archive's "Nifty 10 yr Benchmark G-Sec" is a price index, not a yield. As a result, I could not compute a percentile for the yield gap.
- No official 30-Nov-2026 closing yield print was found.

---

## 4. Market cap / GDP (Nov 2026) and India's premium vs MSCI EM

### Takeaway
Market cap to GDP fell from 138% (Dec 2025) to about 114% (early Apr 2026, Axis). With India's market cap back above US$5 trillion in Nov 2026, it is likely back around 115–125%. That is above the old long-term average of about 76–81% but below the 2024–25 peaks. India's premium to EM has compressed sharply in 2026, though sources disagree badly on its size.

### Cited Findings
- **Market cap/GDP readings**: 138% at 31-Dec-2025 (NSE), compared with 135% a year earlier. Other readings: 132% in FY24, 126% in FY25, and 57% of FY20 GDP in Mar 2020 — via [Bajaj Broking](https://www.bajajbroking.in/share-market-news/india-still-undervalued-buffett-indicator-has-an-answer) and [Business Today (Jan 2026)](https://www.businesstoday.in/markets/stocks/story/warren-buffett-indicator-hits-138-should-stock-investors-be-concerned-509163-2026-01-02)
- **Axis Securities (Apr 2026)**: 114%, down from 138% in Dec 2025 and 125% at FY25-end. The ratio has been above 100% every year since FY21 except FY23 (97%) — [Business Today, 2-Apr-2026](https://www.businesstoday.in/amp/markets/stocks/story/what-buffett-indicator-beer-ratio-em-peer-comparison-suggest-for-market-direction-523677-2026-04-02)
- **Older long-term averages**: about 76% (2020 report) and 81% (2022 report) — [Business Standard 2020](https://www.business-standard.com/article/markets/india-s-market-cap-to-gdp-now-below-long-term-average-of-76-report-120030800959_1.html), [Business Standard 2022](https://www.business-standard.com/article/markets/india-s-market-cap-to-gdp-at-100-versus-long-term-average-of-81-122060500887_1.html)
- **SEBI chairman (Nov 2026)**: India's market capitalisation "has crossed the 5 trillion-dollar mark" — [News On AIR, 20-Nov-2026](https://newsonair.gov.in/indias-equity-market-capitalization-stands-at-approximately-us5-trillion-sebi-chairman/)
- **Nifty 500 constituent market cap**: full market cap sums to about ₹441 lakh crore (free-float about ₹210 lakh crore) across 501 rows on 30-Nov-2026 — computed from the per-stock dataset `n500.json`
- **India vs EM premium**: the sources conflict.
  - MOFSL (Apr 2026): India's premium to EM was 27%, versus a 10-year average of 73%, a peak of 145% and a decadal low of 21% — [Business Today](https://www.businesstoday.in/amp/markets/stocks/story/what-buffett-indicator-beer-ratio-em-peer-comparison-suggest-for-market-direction-523677-2026-04-02)
  - ET (about Oct 2026): MSCI India at 18.5x forward vs MSCI EM at 8.7x, which implies a premium of about 113%. The 10Y averages were 19.7x (India) and 12.05x (EM) — [Lapaas Voice/ET](https://lapaasvoice.com/india-stock-valuations-hit-6-year-low-but-equities-remain-expensive-compared-with-emerging-markets). An EM forward P/E of 8.7x looks implausibly low and should be treated as suspect.
  - JPMorgan: the premium is 65%, down from a peak of 109%. NSE/LSEG data put it at 103% as of 31-Aug (year not confirmed). Dezerv says the relative premium is near a two-decade low — per search summary of [Dezerv](https://www.dezerv.in/blog/indian-equities-in-2026-is-the-earnings-cycle-turning/)
  - Zerodha (Jun 2024): 92% forward-P/E premium, against a 10-year average of about 60% (P/E) and 97% (P/B) — [Zerodha Varsity](https://zerodha.com/z-connect/varsity/how-is-india-placed-among-the-emerging-market-economies)

### Inferences
- **Market cap/GDP estimate.** Axis's 114% was struck around 2-Apr-2026, after a sell-off. Since then the Nifty 500 index rose from 22,684 (30-Apr) to 24,390 (30-Nov), +7.5% (IND), and nominal GDP has grown. A rough estimate for Nov 2026 is therefore about 115–125%. This is an estimate, not a cited figure. It is still roughly 1.5x the pre-2020 long-term average, but well off the 138% of Dec 2025.
- **EM premium.** Every source agrees the premium compressed in 2026 from 2024 peaks. The basis (P/E or P/B, MSCI or Nifty, trailing or forward) varies too much to give a single number.

### Gaps
- No Nov-2026 market cap/GDP figure from NSE, BSE or brokerages was found. I also did not find an authoritative FY27 nominal GDP number or an INR/USD rate to compute one.
- No Nov-2026 MSCI factsheet-based premium was found.

---

## 5. Sector valuation extremes and constituent cheap/expensive vs own history; distribution of constituent P/Es; mid/small premium

### Takeaway
- **Most stretched vs own history**: Pharma and Healthcare (P/E at the 98th percentile of 5Y), Defence (86th), Cement (90th) and Smallcap 100 (93rd).
- **Cheapest vs own history**: FMCG (12th percentile of 5Y; 8th of 10Y), IT (12th of 5Y), Nifty Next 50 (3rd), Consumer Durables, Capital Goods, Bank (23rd) and Financial Services P/B (10th).
- **Constituent P/E distribution has compressed a lot.** Using current constituents, the median P/E fell from 42.7x (Nov 2024) to 39.9x (Nov 2025) to 31.9x (Nov 2026). The count above 50x fell from 179 to 167 to 132, and the count below 15x rose from 59 to 54 to 74.
- **Mid and small premiums diverge.** Midcap 150's P/E premium to Nifty 50 (1.34x) is at its post-2021 average. Smallcap 250's premium (1.53x) is at the 87th percentile, against an average of 1.25x.

### Cited Findings
**Sector index P/E vs own history.** All data from IND; the percentile is the share of month-ends below the current value. "n" is the number of 10Y month-ends with data.

| Index | P/E now | 5Y median | 5Y pctile | 10Y median | 10Y pctile | P/B now (5Y median, pctile) | DY now |
|---|---|---|---|---|---|---|---|
| Nifty Pharma | 47.80 | 33.74 | 98 | 34.90 | 89 | 5.60 (4.94, 92) | 0.51 |
| Nifty Healthcare | 48.95 | 37.75 | 98 | 37.62 | 99 (n=73) | 5.99 (5.46, 83) | 0.47 |
| Nifty Cement (hist. since late 2025) | 34.34 | 28.23 | 90 | — | — | 2.15 (2.18, 30) | 0.63 |
| Nifty India Defence (n=59) | 57.79 | 47.69 | 86 | — | — | 11.07 (10.53, 61) | 0.48 |
| Nifty Services Sector | 22.60 | 21.40 | 83 | 22.63 | 47 | 3.96 (3.98, 48) | 1.69 |
| Nifty Infrastructure | 22.37 | 21.58 | 70 | 22.89 | 44 | 2.87 (3.01, 27) | 1.16 |
| Nifty Auto | 31.38 | 28.87 | 67 | 30.80 | 52 | 4.49 (4.84, 13) | 1.02 |
| Nifty Private Bank | 18.21 | 17.49 | 63 | 22.63 | 32 | 2.28 (2.54, 33) | 0.57 |
| Nifty PSU Bank | 8.35 | 8.17 | 55 | 8.62 | 41 | 1.35 (1.19, 77) | 2.14 |
| Nifty Fin Services ex-Bank | 21.16 | 21.56 | 43 | — | — | 4.01 (3.97, 57) | 0.88 |
| Nifty CPSE | 11.29 | 12.15 | 42 | 10.49 | 58 | 1.84 (2.04, 40) | 3.31 |
| Nifty Energy | 13.46 | 13.94 | 40 | 13.93 | 40 | 2.05 (2.32, 12) | 2.40 |
| Nifty Fin Services | 17.09 | 17.48 | 40 | 21.06 | 20 | 2.68 (3.16, 10) | 0.86 |
| Nifty Chemicals | 41.96 | 43.42 | 38 | — | — | 3.83 (4.20, 14) | 0.53 |
| Nifty Oil & Gas | 10.04 | 10.90 | 37 | 11.44 | 30 | 1.41 (1.71, 7) | 2.90 |
| Nifty Realty | 41.38 | 44.52 | 33 | 48.20 | 30 | 4.30 (3.98, 60) | 0.42 |
| Nifty Media | 38.65 | 59.15 | 32 | 43.72 | 31 | 1.81 (2.21, 33) | 0.84 |
| Nifty Metal | 14.18 | 19.08 | 28 | 16.00 | 41 | 2.55 (2.48, 57) | 1.51 |
| Nifty Bank | 14.32 | 15.44 | 23 | 22.11 | 12 | 1.95 (2.54, 13) | 0.97 |
| Nifty MNC | 35.24 | 39.23 | 20 | 36.26 | 44 | 7.27 (8.43, 8) | 1.54 |
| Nifty Consumer Durables | 58.45 | 65.25 | 17 | 67.35 | 20 | 9.84 (11.76, 12) | 0.45 |
| Nifty Capital Goods (short hist.) | 41.36 | 45.05 | 17 | — | — | 8.69 (9.35, 17) | 0.61 |
| Nifty IT | 20.41 | 26.59 | 12 | 25.31 | 28 | 5.84 (7.74, 15) | 3.43 |
| Nifty FMCG | 34.85 | 41.89 | 12 | 41.95 | 8 | 8.24 (10.68, 8) | 2.32 |
| Nifty Next 50 | 17.93 | 22.19 | 3 | 26.62 | 2 | 3.55 (4.05, 18) | 1.33 |

- **Nov-end P/E paths** (IND):
  - Nifty IT: 15.4 (2016), 35.3 (2021), 34.2 (2024), 26.5 (2025), 20.4 (2026).
  - Nifty FMCG: 46.1 (2024), 40.7 (2025), 34.9 (2026), the lowest Nov reading since 2016 (34.8).
  - Nifty Pharma: 34.0 (2025), 47.8 (2026).
  - Nifty Bank: 28.0 (2016), 54 (2018), 14.2 (2024), 14.3 (2026).
- **Constituent P/E distribution, Nifty 500.** The 30-Nov-2026 list has 501 rows; positive P/E is available for 467 (34 are missing, mostly loss-makers or no-data). Source: [PEF](https://nsearchives.nseindia.com/content/equities/peDetail/PE_301126.csv); the `n500.json` P/E values are identical.

  | Snapshot (current constituents) | Covered | Median | P25–P75 | >50x | >100x | 25–50x | 15–25x | <15x |
  |---|---|---|---|---|---|---|---|---|
  | 30-Nov-2026 | 467 | 31.9 | 19.5–54.8 | 132 | 31 | 160 | 101 | 74 |
  | 28-Nov-2025 | 439 | 39.9 | 23.2–62.2 | 167 | 36 | 152 | 66 | 54 |
  | 29-Nov-2024 | 408 | 42.7 | 23.4–66.5 | 179 | 37 | 112 | 58 | 59 |

  Sources: [PEF 2025](https://nsearchives.nseindia.com/content/equities/peDetail/PE_281125.csv), [PEF 2024](https://nsearchives.nseindia.com/content/equities/peDetail/PE_291124.csv).
- **Positive-earnings aggregate.** The free-float-weighted harmonic P/E of the 467 positive-P/E constituents is 21.5x, consistent with the official 22.79 (computed).
- **Median P/E by segment, 30-Nov-2026**:

  | Segment | Median P/E | >50x | <15x |
  |---|---|---|---|
  | Nifty 50 | 31.3 | 13 | 8 |
  | Next 50 | 34.6 | 12 | 15 |
  | Midcap 150 | 35.3 | 42 | 19 |
  | Smallcap 250 | 30.6 | 65 | 32 |

  The median stock is far more expensive than the cap-weighted index, because heavy-weight financials and energy stocks sit at 10–20x.
- **Industry P/E** (free-float-weighted harmonic / median):
  - Highest: Consumer Services 92.0 / 51.7 (Eternal at 711x, Trent at 91x); Consumer Durables 53.8 / 49.5; Healthcare 49.3 / 53.5; Capital Goods 39.5 / 45.6.
  - Lowest: Metals & Mining 11.8; Oil, Gas & Consumable Fuels 12.8; Financial Services 16.4; Power 16.4; IT 20.7.
- **Large constituents that de-rated sharply, Nov-2025 → Nov-2026** ([PEF](https://nsearchives.nseindia.com/content/equities/peDetail/PE_301126.csv)):

  | Stock | Nov-2025 | Nov-2026 | Nov-2024 (if noted) |
  |---|---|---|---|
  | INFY | 23.8 | 15.2 | 28.6 |
  | TCS | 22.9 | 18.0 | 32.2 |
  | HCLTECH | 26.0 | 21.1 | — |
  | HINDUNILVR | 53.2 | 33.0 | — |
  | ITC | 25.1 | 19.9 | — |
  | TITAN | 93.4 | 59.0 | — |
  | ASIANPAINT | 78.9 | 49.5 | — |
  | M&M | 34.7 | 20.0 | — |
  | HDFCBANK | 21.5 | 16.5 | — |
  | NTPC | 14.1 | 10.2 | — |
  | BAJAJ-AUTO | 29.6 | 22.5 | — |
  | TATASTEEL | 51.4 | 17.4 | — |
  | JSWSTEEL | 54.3 | 10.2 | — |

  The steel names are earnings-cycle driven.
- **Large constituents that re-rated or stayed expensive**:

  | Stock | Nov-2025 | Nov-2026 |
  |---|---|---|
  | DIVISLAB | 74.7 | 91.3 |
  | TECHM | 32.8 | 63.9 |
  | ICICIBANK | 17.6 | 19.4 |
  | KOTAKBANK (Nov-2024: 16.0) | 22.1 | 23.2 |
  | SUNPHARMA | 41.7 | 41.5 |
  | BEL | 55.2 | 47.0 |
  | HAL | 36.3 | 35.4 |
- **Mid/small P/E premium vs Nifty 50** (ratio of trailing P/Es, computed from IND, since Apr-2021):
  - Midcap 150: 28.6 / 21.3 = 1.34x vs an average of 1.40x (51st percentile). The range ran from 1.07x up to 1.99x, the peak in Dec 2024.
  - Smallcap 250: 32.54 / 21.3 = 1.53x vs an average of 1.25x (87th percentile). The minimum was 0.83x and the peak 1.78x in Sep 2026.
  - On P/B: Midcap 150 at 4.04 vs Nifty 50 at 3.21 is a 1.26x premium; Smallcap 250 at 3.47 is 1.08x.

### Inferences
- The valuation extremes are sector-specific, not market-wide.
  - Healthcare and Pharma are the clear "expensive vs own history" pocket, near or at decade highs.
  - FMCG, IT and Consumer Durables, the traditional premium sectors, are at or near 5–10Y lows on both P/E and P/B. IT's dividend yield of 3.43% is notable.
  - Banks and financials are below their 5Y median on P/B.
- The fall in the median constituent P/E from about 40x to about 32x within a year is a much larger de-rating than the index P/E shows (24.5 → 22.8). The broad, mid-tier and expensive-growth part of the Nifty 500 compressed most. Even so, 132 of 467 constituents (28%) still trade above 50x trailing.
- The smallcap premium to large caps is near its post-2021 high on P/E but modest on P/B. This suggests smallcap earnings deteriorated in 2026 rather than prices running up: the Smallcap 250 P/E rose to 34.5 in Sep-2026 while the index stayed range-bound. On earnings-adjusted measures, smallcaps are the most stretched cap segment. Midcaps sit at an average premium.

### Gaps
- Per-stock P/E history is only available from the NSE peDetail archive for Nov-2024, Nov-2025 and Nov-2026. Earlier months returned HTTP 404, so 5Y or 10Y per-stock percentiles could not be computed.
- Historical distributions use today's constituents, which introduces survivorship and inclusion bias.
- I have not verified whether NSE's per-stock P/E uses standalone or consolidated EPS. Some outliers, such as ETERNAL at 711x, suggest standalone or trailing-loss effects.
- No sector forward P/E vs history from brokerages (Nov 2026) was found.

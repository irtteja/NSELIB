# Nifty 500 semi-annual review (effective end-March 2027): likely inclusions and exclusions

Data as of 30 Nov 2026 (written 1 Dec 2026). **This is a model, not an announcement.** The real review uses six months of data, Aug 2026 to Jan 2027. This model covers 81 of roughly 123 trading days (about 66%), so the December 2026 and January 2027 prices and turnover will change the result, especially near the cut-offs.

**Method**
- **Market cap.** Every trading day from 3 Aug to 30 Nov 2026 was read from the NSE archive full bhavcopy ([sec_bhavdata_full](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_30112026.csv)), with 81 unique dates after removing the files NSE returns for holidays. Daily full mcap = close × issue size. Issue size comes from the PR-bhavcopy `MCAP` file, sampled every 5th trading day (16 snapshots; the 14 Sep snapshot returned 404) ([PR bhavcopy archive](https://nsearchives.nseindia.com/archives/equities/bhavcopy/pr/PR301126.zip)).
- **Universe.** Series EQ and BE only. SME, ETFs, bonds and the BZ series are excluded.
- **Turnover.** Average daily turnover = sum of turnover ÷ days present.
- **Symbol renames merged.** ICICIPRULI→ICICILIFE (from 23 Oct) and HEG→HEGAM (from 22 Sep).
- **Projection column.** "rkP" assumes Dec–Jan mcap stays at the 30 Nov level for about 42 more trading days.
- **Outputs.** Full ranking: `/tmp/claude-0/-home-user-NSELIB/c9bec216-bd0e-5b3c-96ca-282aa41b5511/scratchpad/rebal/nifty500_rank_aug_nov_2026.csv`. Code: `/tmp/claude-0/-home-user-NSELIB/c9bec216-bd0e-5b3c-96ca-282aa41b5511/scratchpad/rebal/code/`.

## Q1. Rules and calibration: does the model reproduce the last review?

### Takeaway
The rules are from the Nov 2026 methodology. I re-ran the same model on Feb–Jul 2026 data, the window for the Aug 2026 review, and it matched the actual outcome:
- Every turnover-driven exclusion had a modelled turnover rank above 800.
- No retained constituent had a turnover rank above 800.
- The non-turnover exclusions were the worst-ranked names by mcap (about rank 600–760).

So the turnover cut-off at 800 is applied strictly and is the main driver of exclusions.

### Cited Findings
- **Eligibility for Nifty 500.** All of these apply ([NSE Indices Methodology Document, Nov 2026](https://www.niftyindices.com/Methodology/Method_NIFTY_Equity_Indices.pdf)):
  - IWF ≥ 0.10, OR 6-month average free-float mcap ≥ 25% of the 6-month average full mcap of the smallest existing constituent.
  - Traded on ≥ 90% of days.
  - Average impact cost ≤ 1%.
  - Rank within the top 800 on both average daily turnover and average daily full mcap.
  - Newly listed securities are tested on one month of data.
  - REITs are eligible.
  - The review uses six months of data ending January and July.
- **Inclusion, exclusion and the cap.** Same source:
  - A stock is included if its full-mcap rank is ≤ 350, or its full mcap is ≥ 1.5× that of the smallest constituent.
  - A stock is excluded if its mcap or turnover rank is worse than 800, or it fails eligibility, or it is suspended, delisted or under a scheme of arrangement.
  - The maximum is 25 replacements per review. The asterisk says the cap does not apply to corporate-action cases.
- **Older rule for new listings.** The Nov 2019 broad-market methodology used three months of data for new listings, not one ([NSE Indices broad market methodology 2019](https://www.niftyindices.com/Methodology/Method_NIFTY_Broad_Market_Indices.pdf)). The Nov 2026 document supersedes this.
- **Recent reviews had more than 25 changes.** The Aug 2026 review had 27 exclusions and 27 inclusions (effective 30 Sep 2026). The Feb 2026 review had 31 and 31 ([Aug 2026 press release](https://www.niftyindices.com/Press_Release/ind_prs10082026.pdf); [Feb 2026 press release](https://www.niftyindices.com/Press_Release/ind_prs23022026.pdf)).
- **Calibration against Aug 2026 (my computation, Feb–Jul 2026 window, 122 trading days, 800th average daily turnover (ADT) = Rs 18.5 cr):**
  - Turnover exclusions, with modelled turnover rank: 3MINDIA 842, ABLBL 820, BAYERCROP 921, BIKAJI 1044, BLUEDART 1161, BBTC 1142, CHALET 989, DCMSHRIRAM 1029, ERIS 888, GODIGIT 801, INDGN 875, JSWDULUX 1085, JUBLPHARMA 917, THELEELA 869, NIVABUPA 817, PFIZER 861, SBFC 903, SPLPETRO 978, TRAVELFOOD 1121. That is 19 names. Some of them had mcap ranks of 240–400.
  - Other exclusions were the lowest-ranked names by mcap: ABFRL 646, BLUEJET 607, MAPMYINDIA 761, LATENTVIEW 704, NEWGEN 685, SAPPHIRE 738, SAREGAMA 649, SONATSOFTW 648.
  - Inclusions ranked 303–492 by mcap.
  - The worst-ranked constituents that were retained were CLEAN 625, TTML 622, RHIM 619 and TEJASNET 612.
  - Source data: [NSE archives full bhavcopy](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_31072026.csv) and the press release above.

### Inferences
- **How the cap seems to work.** The Aug review was 19 compulsory (turnover) exclusions plus 8 discretionary ones, against 27 qualifying inclusions (4 of them Vedanta demerger entities). This suggests the 25 cap limits discretionary swaps but does not override compulsory exclusions.
- **Stocks on the line in practice.** Constituents ranked about 600+ on mcap are exposed when there are enough qualifying inclusions. Constituents ranked about 620 were retained in August.

### Gaps
- Impact cost could not be computed from the archive files. Stocks with large free float and modest turnover could in theory fail it, but none of the top candidates looks at risk given their turnover.
- NSE's exact turnover denominator (days traded vs. all days) is not specified. I used days present, which matters only for new listings.

## Q2. Which non-constituents rank in the top 350/400 (strong inclusion candidates)?

### Takeaway
Ten names are near-certain inclusions:
- Nine eligible non-constituents ranked ≤ 350 on Aug–Nov average full mcap: Jio Platforms (JPL), SBI Funds Management, Manipal Health, Mahanadi Coalfields, Indo-MIM, Dhoot Transmission, Zetwerk, Gujarat Energy and Milky Mist.
- Diamond Power (rank 364), which qualifies through the 1.5× rule.

After them comes a deep queue of names ranked 364–500 that clear the 1.5× smallest-constituent hurdle of Rs 10,707 cr.

### Cited Findings
**Cut-offs** (my computation; Aug–Nov 2026 average full mcap, Rs crore):

| Measure | Value |
|---|---|
| Rank 350 | 22,016 |
| Rank 400 | 17,531 |
| Rank 500 | 13,436 (CANHLIFE) |
| Rank 800 | 5,521 |
| 800th ADT | Rs 21.4 cr (up from 18.5 in Feb–Jul) |
| Smallest constituent | TTML, 7,138 (excluding the temporary HEGRAPHITE spin-off) |
| 1.5× hurdle | 10,707 |

**Eligible non-constituents ranked ≤ 350, plus DIACABS** (avg = Aug–Nov average full mcap in Rs cr; rkP = projected rank; TO rank = turnover rank; FF/IWF from BSE `getScripTradingStats`):

| Rank | Symbol | Avg mcap | Last (30 Nov) | rkP | ADT Rs cr (TO rank) | Listed | FF Rs cr / IWF |
|---|---|---|---|---|---|---|---|
| 2 | JPL (Jio Platforms) | 12,92,914 | 12,95,711 | 2 | 2,434 (2) | 28 Oct 2026 | 28,161 / ~0.02 |
| 107 | SBIFUNDS | 1,07,751 | 1,04,530 | 111 | 81 (356) | 21 Jul 2026 | 8,644 / ~0.08 |
| 129 | MANIPALHOS | 91,836 | 92,747 | 128 | 136 (233) | 5 Aug 2026 | 8,399 / ~0.09 |
| 133 | MAHACOAL | 87,723 | 87,753 | 135 | 1,086 (9) | 27 Nov 2026 | 6,600 / ~0.07 |
| 198 | INDOMIM | 54,122 | 69,237 | 189 | 223 (136) | 30 Jul 2026 | 11,408 / ~0.17 |
| 279 | DHOOTTRANS | 31,276 | 34,237 | 271 | 383 (62) | 17 Aug 2026 | 4,159 / ~0.12 |
| 295 | ZETWERK | 28,834 | 32,914 | 275 | 233 (124) | 23 Oct 2026 | 4,967 / ~0.16 |
| 338 | GUJENERGY | 23,153 | 23,591 | 334 | 41 (558) | old listing | 10,797 / ~0.45 |
| 348 | MILKYMIST | 22,063 | 27,803 | 324 | 226 (132) | 18 Aug 2026 | 3,057 / ~0.11 |
| 364 | DIACABS | 20,697 | 21,270 | 358 | 46 (524) | old | 5,355 / ~0.26 |

- Every IWF below 0.10 in this table (JPL, SBIFUNDS, MANIPALHOS, MAHACOAL) still passes the alternative free-float test. Their free-float mcap is far above 25% × 7,138 ≈ Rs 1,785 cr.
- **Listing dates:**
  - SBI Funds Management listed on NSE on 21 Jul 2026 at Rs 613.30, after an IPO of about Rs 9,813 cr ([Groww](https://groww.in/blog/sbi-funds-management-shares-list-at-6-85-premium-debuts-at-613-on-nse); [5paisa](https://www.5paisa.com/news/sbi-funds-management-to-debut-on-july-21-after-rs9813-crore-ipo)). It was therefore under one month old at the 31 Jul 2026 cut-off, which explains why the Aug review missed it.
  - Indo-MIM listed on 30 Jul 2026 at Rs 700, against an issue price of Rs 485 ([5paisa](https://www.5paisa.com/news/indo-mim-ipo-listing); [Angel One](https://www.angelone.in/news/ipos/indo-mim-ipo-lists-at-45-premium-on-bse-debuts-at-703-per-share)).
  - Jio Platforms listed on 28 Oct 2026 at Rs 1,358, against an issue price of Rs 1,119 ([Groww](https://groww.in/blog/jio-platforms-shares-list-at-21-36-premium-on-nse-bse); [YourStory](https://yourstory.com/2026/10/jio-platforms-nse-strong-stock-market-debut)). NSE Indices added JPL to the Nifty IPO index effective 3 Nov 2026 ([NSE Indices press release 29 Oct 2026](https://www.niftyindices.com/Press_Release/ind_prs29102026_1.pdf)).
  - Mahanadi Coalfields: IPO open 19–23 Nov 2026, price band Rs 129–136, about Rs 8,981 cr offer-for-sale by Coal India, scheduled listing 27 Nov 2026 ([Anand Rathi](https://anandrathi.com/ipo/mahanadi-coalfields-ltd-ipo-details); [Groww](https://groww.in/ipo/mahanadi-coalfields-ipo)). The bhavcopy shows MAHACOAL trading from 27 Nov 2026.
  - Gujarat Energy (GUJENERGY) is the former Gujarat Gas Ltd. GSPC, GSPL and GSPC Energy merged into it effective 1 May 2026, and it was renamed on 14 May 2026. NSE moved it from the BE series to EQ from 16 Jul 2026 ([stockanalysis / NSE circular CML74908 via search](https://stockanalysis.com/quote/nse/GUJENERGY/); [NSE circular](https://nsearchives.nseindia.com/content/circulars/CML74908.pdf)). GUJGASLTD was excluded from Nifty 500 in Feb 2026 ([Feb 2026 press release](https://www.niftyindices.com/Press_Release/ind_prs23022026.pdf)).
- **Next queue: eligible and above the 1.5× hurdle, ranks 374–466.** Format is rank, avg mcap in Rs cr, projected rank:
  - THELEELA 374 / 19,526 / rkP 357
  - HAPPYFORGE 386 / 18,807
  - LALITHAA 387 / 18,710 (listed 24 Aug)
  - SHILPAMED 394 / 17,876
  - ALIVUS 408
  - APLLTD 412 (rkP 393)
  - GRWRHITECH 416
  - AEQUS 421
  - AGARWALEYE 427 (rkP 403)
  - ESDS 428 (listed 4 Sep)
  - SHADOWFAX 432
  - ASTRAMICRO 435
  - SIGMAADV 438
  - MOLBIO 449 (listed 17 Aug)
  - JUBLPHARMA 450
  - APOLLO 462
  - JNPR 464 (Juniper Green, listed 6 Aug)
  - SHAILY 466
- **Further queue, ranks 471–489.** HORIZONIND 471, INDGN 473, ARVIND 475, NAZARA 476, MARKSANS 477, AVALON 478, LUMAXTECH 485, SEDEMAC 489. Recent IPOs nearby: BONFIG 497 (listed 23 Oct), KARAMTARA 542, EDELALTS 546.
- **Would rank ≤ 350 but fail the turnover rule (rank > 800).** None of these can enter on current data:
  - 3MINDIA: mcap rank 253, TO rank 957
  - TVSHLTD: 316 / 1,169
  - METROBRAND: 322 / 1,317
  - PGHH: 325 / 1,066
  - HATSUN: 327 / 1,204
  - GODIGIT: 328 / 880
  - SUNDRMFAST: 329 / 801
  - GRINDWELL: 355 / 1,227
  - KIOCL: 356 / 1,380

### Inferences
- **JPL.** It ranks #2 by full mcap, so it is a certain Nifty 500 inclusion on the one-month new-listing rule. Its IWF is about 0.02, so it qualifies only through the 25%-of-smallest free-float test. It enters with a small free-float weight. Its Nifty 50/Next 50 treatment is a separate question: press coverage expects Nifty 50 entry only around Sep 2027, which is unverified ([Upstox](https://upstox.com/news/market-news/stocks/why-jio-platforms-is-not-part-of-the-nifty-50-index-despite-being-second-largest-company-by-market-cap/article-202814/)).
- **MAHACOAL.** It has only 2 days of data so far, but it will have more than one month by 31 Jan 2027. At about Rs 88k cr it ranks about 133, so it is a near-certain inclusion.
- **Where they land in the size segments.** SBIFUNDS, MANIPALHOS, MAHACOAL and INDOMIM (ranks 107–198) would sit in the Midcap 150 range. DHOOTTRANS, ZETWERK, GUJENERGY and MILKYMIST would sit in the Smallcap 250 range.
- **SUNDRMFAST is the swing name.** It is one place off on turnover (rank 801). If its turnover improves in Dec–Jan it becomes a compulsory rank-≤350 inclusion. GODIGIT (880) is less likely to get there.
- **Fragile IPO candidates.** Recent IPOs with heavy post-listing turnover (ESDS, LALITHAA, JNPR) have falling mcaps. ESDS has slipped to rank 496 on its 30 Nov value. These are the most fragile candidates.

### Gaps
- **REITs.** The PR market-cap file has no units-outstanding data for series RR, so REITs (e.g. Mindspace, Knowledge Realty, Nexus) are not ranked. EMBASSY, BIRET and BAGMANE were added in Sep 2026 and are assumed to stay. Whether any other REIT qualifies is unresolved.
- **Free float for JNPR.** BSE free-float mcap is Rs 1,359 cr, which gives IWF about 0.098 (below 0.10) and is also below the Rs 1,785 cr alternative test. JNPR may be ineligible on free float. Not verified with NSE's IWF.
- **Other IPOs.** I did not find a complete NSE list of mainboard IPOs since Aug 2026. Listings are inferred from bhavcopy first-trade dates; the "late starters" list is in the CSV. Any IPO listing after 31 Dec 2026 can still qualify (one month by 31 Jan).

## Q3. Which constituents rank worst, and which fail turnover (likely exclusions)?

### Takeaway
On Aug–Nov data, 36 constituents fail the top-800 turnover test, against an ADT cut-off of Rs 21.4 cr. About 19 of these are robust failures (turnover rank above 870). About 17 are borderline (ranks 802–870) and could flip with Dec–Jan data. Beyond the compulsory exclusions, the worst-ranked eligible constituents by mcap are TTML, RHIM, ZEEL, CLEAN, RAILTEL, HEGAM, BSOFT, RPOWER, NCC, SWANCORP and TEJASNET. All of them rank about 640–706, below the levels at which names were dropped in August.

### Cited Findings
Source for all rows below: my computation from [NSE archive full bhavcopy](https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_30112026.csv). Format is symbol (mcap rank / turnover rank / ADT in Rs cr).

- **Robust turnover failures (rank above 870), about 19:**
  - UTIAMC (557 / 1161 / 8.8)
  - DOMS (520 / 1127 / 9.7)
  - UCOBANK (282 / 1079 / 10.7)
  - CIEINDIA (470 / 1050 / 11.4)
  - IOB (182 / 1026 / 12.3)
  - HONAUT (292 / 1003 / 12.9)
  - GILLETTE (330 / 995 / 13.1)
  - EIHOTEL (384 / 989 / 13.3)
  - TIMKEN (337 / 984 / 13.5)
  - KIRLOSBROS (482 / 982 / 13.7)
  - CANHLIFE (500 / 981 / 13.7)
  - NUVOCO (543 / 954 / 14.8)
  - AADHARHFC (372 / 946 / 15.0)
  - INDIAMART (590 / 934 / 15.5)
  - MMTC (633 / 912 / 16.3)
  - TRIDENT (544 / 895 / 17.1)
  - SUMICHEM (353 / 885 / 17.6)
  - CANFINHOME (583 / 877 / 17.9)
  - AAVAS (595 / 876 / 17.9)
- **Borderline turnover failures (ranks 802–874), about 17:**
  - RAINBOW 874, ZYDUSWELL 866, BHARATCOAL 859, ASAHIINDIA 856, BERGEPAINT 852
  - CCL 847, NAVA 846, SOBHA 845, KSB 842, CHAMBLFERT 835
  - TECHNOE 829, RAMCOCEM 827, AIIL 823, LINDEINDIA 816, ABSLAMC 814
  - ACC 805, BATAINDIA 802
- **Constituents just inside the turnover cut-off (ranks 740–800; at risk if Dec–Jan turnover is weak):**
  - CRISIL 798, JUBLINGREA 795, MGL 792, ZFCVINDIA 791, JKTYRE 787
  - POLYMED 786, ABBOTINDIA 785, HOMEFIRST 783, NTPCGREEN 782, CONCORDBIO 780
  - ATUL 777, SJVN 773, RAILTEL 772, IRB 770, JKCEMENT 769
  - CENTRALBK 767, RHIM 764, JSWCEMENT 763, CHOLAHLDNG 757, SUNDARMFIN 751
  - BAJAJHFL 746, JBMA 742
- **Worst-ranked constituents that pass eligibility (discretionary exclusion pool).** Format is mcap rank / Aug–Nov average in Rs cr:
  - TTML 706 / 7,138
  - RHIM 678 / 7,655
  - ZEEL 673 / 7,740
  - CLEAN 653 / 8,264
  - RAILTEL 651 / 8,340
  - HEGAM 650 / 8,370 (merged with pre-rename HEG)
  - BSOFT 649
  - RPOWER 646
  - NCC 645
  - SWANCORP 640
  - TEJASNET 639
  - LEMONTREE 629
  - INTELLECT 628
  - TARIL 624
  - AFCONS 616
  - FIRSTCRY 607
  - OLECTRA 605
  - BLS 600
  - JWL 599
- **No constituent ranks beyond 800 on mcap.** The worst is TTML at 706.
- **HEGRAPHITE** (the spun-off HEG Ltd, BE series) has traded since 27 Nov 2026. It is the temporary spin-off entry in the constituent file ([Nifty 500 constituent list](https://nsearchives.nseindia.com/content/indices/ind_nifty500list.csv)).

### Inferences
- **Scenario A: the four-month picture holds (36 compulsory turnover exclusions).** Inclusions would run from the top of the eligible pool down to about mcap rank 490: the 10 names in Q2, then THELEELA through SEDEMAC. That would give about 36 changes, more than the 31 in Feb 2026. Discretionary swaps of the TTML/RHIM/ZEEL tail would probably be crowded out.
- **Scenario B, my base case.** Here about 19–25 turnover failures stick.
  - **Exclusions:** the robust turnover list, plus the lowest-ranked names (TTML, RHIM, ZEEL, CLEAN, RAILTEL, HEGAM/BSOFT) up to about 25–30 total.
  - **Inclusions:** the 10 names in Q2, then THELEELA, HAPPYFORGE, LALITHAA, SHILPAMED, ALIVUS, APLLTD, GRWRHITECH, AEQUS, AGARWALEYE, SHADOWFAX, ASTRAMICRO, SIGMAADV, MOLBIO, JUBLPHARMA, ESDS (order roughly by rank).
- **Large-cap turnover failures.** IOB (rank 182) and UCOBANK (282) are tiny-float PSU banks, and BERGEPAINT/LINDEINDIA/AIIL (ranks 193–215) are also failing on turnover. On the August precedent (3MINDIA was excluded at mcap rank 240), size does not protect them, so their exclusion is plausible. These would be the most newsworthy exclusions.
- **Effect of the 800th-turnover threshold.** The 800th ADT has risen from Rs 18.5 cr to Rs 21.4 cr. If December–January turnover is lower, the threshold falls and most of the borderline names survive.

### Gaps
- **No brokerage preview found.** I found no Nuvama Alternative & Quantitative Research or IIFL Alternative Research preview of Nifty 500 changes for March 2027 published by 1 Dec 2026. Search turned up only Nifty 50 commentary: Divi's Labs and TVS Motor as candidates per Quiddity Leaderboard ([Lapaas Voice](https://lapaasvoice.com/divis-labs-tvs-motor-could-replace-max-healthcare-hdfc-life-in-march-2027-nifty-review/); [Sahi](https://www.sahi.com/news/divi-s-laboratories-emerges-as-nifty-inclusion-contender-with-824-million-inflows)). There is nothing to cross-check this model against.
- **Corporate actions.** Pending schemes of arrangement among constituents, which would trigger exclusions outside the cap, were not screened.

## Q4. Estimated passive flows

### Takeaway
Funds that track the Nifty 500 itself are small, about Rs 4,400 cr in total, so they bring negligible flows: about Rs 0.3–6 cr per name. The material flows come from the derived indices that require Nifty 500 membership:
- Nifty Midcap 150 trackers: about Rs 15,800 cr.
- Nifty Smallcap 250 trackers: about Rs 10,300 cr.

On those, a typical new name might attract roughly Rs 10–70 cr. JPL's flow depends on its Nifty 100/Next 50 treatment rather than on the Nifty 500.

### Cited Findings
- **AUM as of May 2026 (Rs cr)** ([NSE Indices Nifty Passive Fund Report, June 2026](https://niftyindices.com/Nifty_Passive_Insights/NiftyPassiveFundReport-June2026.pdf)):
  - **Nifty 500 index funds:** Motilal Oswal 2,967; SBI 760; Axis 300; ICICI Pru 89; DSP 14. Motilal Oswal Nifty 500 ETF 273. Total ≈ 4,400.
  - **Nifty500 Multicap 50:25:25:** about 584 (HDFC 473, Navi 27, Mirae ETF 84).
  - **Nifty 500 Equal Weight:** Nippon 475.
  - **Nifty Midcap 150:** ETFs ≈ 6,417 (e.g. Nippon 3,474, Mirae 1,763); index funds ≈ 9,352 (Motilal 3,589, Nippon 2,486, ICICI 1,102, SBI 1,094, HDFC 619, ABSL 462).
  - **Nifty Smallcap 250:** ETFs ≈ 2,792 (HDFC 2,481); index funds ≈ 7,532 (Nippon 3,111, SBI 1,582, Motilal 1,144, ICICI 685, HDFC 662, JioBlackRock 348).
- **Motilal Oswal Nifty 500 ETF** was about Rs 298 cr in Sep 2026 ([Tickertape](https://www.tickertape.in/stocks/collections/nifty-500-etfs)).
- **Total Nifty 500 free-float mcap** is about Rs 2.10 crore crore (Rs 210 lakh cr), from the BSE free-float mcap of current constituents (local `n500.json`). By segment:
  - Midcap 150 free float ≈ Rs 43.4 lakh cr.
  - Smallcap 250 free float ≈ Rs 22.8 lakh cr.

### Inferences
Estimated flows, computed as AUM × free-float weight using BSE free-float mcap. These are rough and ignore AUM growth since May 2026 and the effect of index changes on weights.

| Name | Likely segment | Nifty 500 trackers | Segment trackers |
|---|---|---|---|
| JPL | Nifty 100/Next 50 path | ~Rs 6 cr | Depends on Nifty 100/Next 50 decision (not modelled) |
| SBIFUNDS | Midcap 150 | ~Rs 1.8 cr | ~Rs 31 cr |
| MANIPALHOS | Midcap 150 | ~Rs 1.8 cr | ~Rs 31 cr |
| MAHACOAL | Midcap 150 | ~Rs 1.4 cr | ~Rs 24 cr |
| INDOMIM | Midcap 150 | ~Rs 2.4 cr | ~Rs 41 cr |
| GUJENERGY | Smallcap 250 | ~Rs 2.3 cr | ~Rs 49 cr |
| ASTRAMICRO | Smallcap 250 | — | ~Rs 68 cr |
| SHADOWFAX | Smallcap 250 | — | ~Rs 49 cr |
| SHILPAMED | Smallcap 250 | — | ~Rs 47 cr |
| ZETWERK | Smallcap 250 | — | ~Rs 22 cr |
| DHOOTTRANS | Smallcap 250 | — | ~Rs 19 cr |
| MILKYMIST | Smallcap 250 | — | ~Rs 14 cr |
| ESDS / LALITHAA (low float) | Smallcap 250 | — | ~Rs 6–9 cr |

- **Outflows from exclusions.** Names excluded from the Midcap 150 (IOB, BERGEPAINT, LINDEINDIA, AIIL are current Midcap 150 constituents) face proportional outflows from Midcap 150 trackers, at about 0.1–0.3% weight each (roughly Rs 20–50 cr).
- **Equal-weight funds.** These add about Rs 1 cr per name (475 ÷ 500).

### Gaps
- Active funds benchmarked to the Nifty 500, and global passive funds, are not counted.
- Exact free-float weights depend on NSE's IWF and on index-level capping.
- AUM is as of May 2026. No Nov 2026 figure was obtained.

# JNJ assumptions, challenges, and base-year normalizations

All amounts are USD millions.  Historical facts come from JNJ's FY2023–FY2025 Forms 10-K; primary links and locators are in `Lab 10 jnj_proforma.md`.

| Driver | Value / basis | Challenge | Evidence that would change it |
|---|---|---|---|
| Revenue growth | 5.0%, 4.0%, 4.0%, 3.5%, 3.0%; below FY2025 reported 6.0% because STELARA reduced operational growth by about 6.2 points | Replacement medicines and MedTech could offset erosion faster, or biosimilars could erode faster | Quarterly STELARA, DARZALEX, CARVYKTI, TREMFYA, CAPLYTA, and MedTech sales bridge |
| Gross margin | 68.0%; within FY2023–FY2025 67.9%–69.1% range | Pricing or mix could make historic range unrepresentative | Quarterly gross margin and price/mix commentary |
| SG&A / gross profit | 37.0%; historic range 36.7%–37.3% | Launch spending or legal costs may not scale with gross profit | Segment expense and litigation disclosures |
| R&D / revenue | 15.5%; near FY2025 level | Pipeline investment may rise to replace patent losses | R&D guidance and clinical/pipeline updates |
| D&A / PP&E | 32.4%; FY2025 cash-flow D&A / PP&E | This includes intangible amortization, not only PP&E depreciation | Fixed-asset and intangible-amortization note |
| Capex / revenue | 5.0%; FY2025 additions to PP&E were 5.13% of sales | Manufacturing and acquisition investment could need more cash | Cash-flow statement and capex guidance |
| Working capital | Inventory days 171.3; other investment 1% of incremental revenue | Large legal, tax, and acquisition balances make simple sales percentages unreliable | Inventory, receivable, payables, and acquisition disclosures |
| Tax rate | 18.0%; near FY2025 17.73% | Geographic mix, settlements, and discrete tax items may change it | Tax note and quarterly effective tax rate |
| WACC | CAPM/market-weighted 5.88%; documented in model | Beta, ERP, debt cost, and rate curve are estimates | Rebuilt beta window, Treasury curve, credit spreads, capital structure |
| Terminal growth | 3.0%; below explicit growth path | May overstate mature patent-portfolio growth | Durable product growth, patent-loss evidence, long-run nominal-growth evidence |
| Minimum cash | $10,000m; conservative liquidity floor below FY2025 $19,709m cash | Could be too high (unnecessarily reducing excess cash) or too low (ignoring liquidity needs) | Treasury policy, debt maturities, acquisition commitments, and management liquidity guidance |
| PP&E depreciation split | 12.0% of opening PP&E; residual total D&A is intangible amortization | Total cash-flow D&A includes intangible amortization, so treating all D&A as PP&E depreciation would distort PP&E and FCFF | Fixed-asset roll-forward and intangible-amortization note |
| Dividend policy | $12,750m in FY2026, growing 3% annually; near FY2025 cash dividends | Dividend growth could exceed distributable cash or be cut if legal/capital needs increase | Board dividend declaration, cash-flow statement, legal and acquisition commitments |

## Dashboard bounds

The dashboard uses bounded controls for scenario work, not evidence that every endpoint is equally likely. Revenue growth moves the complete path by +/-1.0 percentage point, matching the documented low/base/high causal cases. Gross margin's 64%–72% UI range is a deliberate stress range around the 67.9%–69.1% three-year history; its one-at-a-time standard sensitivity remains +/-1.0 point. R&D, capex, tax, WACC, and terminal-growth bounds are stress-test guardrails shown to the user; the assumption table and sensitivity output disclose the narrower standard test range used for ranking.

## Contamination / normalization catalog

| Item | Risk to unadjusted base year | Treatment |
|---|---|---|
| STELARA biosimilar erosion | Makes 2025 headline growth non-recurring | Forecast below reported growth; monitor product bridge |
| Acquisition/divestiture contribution | Added 1.1 points to FY2025 reported growth | Do not extrapolate reported growth mechanically |
| Price pressure | Depressed FY2025 gross margin | Base margin is near low end of history |
| Talc-reserve reversal and unusual legal items | Distorts reported EPS and P/E comparability | Retain reported-EPS P/E only as a qualified reference; do not call it recurring earnings |


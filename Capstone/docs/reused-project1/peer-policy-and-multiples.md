# Comparable-company policy and multiple consistency

## Policy fixed before selection

Use listed USD operating companies with global regulated healthcare-product economics, positive FY2025 GAAP diluted EPS, and material medical-product or prescription-medicine exposure.  Qualify a peer rather than call it identical when one JNJ segment is absent. Exclude insurers, providers, distributors, CRO/CMOs, consumer-only companies, and loss-making biotech. Use the same September 10, 2026 closing-price date and fiscal-year-2025 financial basis throughout.

ABT qualifies as a diversified medical-products reference but differs through diagnostics, nutritionals, and branded generics. MRK qualifies for global prescription-drug/vaccine economics but lacks MedTech and includes Animal Health. Both are qualified, not identical.

## Calculations

Run `python jnj_peer_multiples.py`. The program calculates both required types:

- **Equity-value multiple:** P/E, using same-date close divided by FY2025 reported GAAP diluted EPS. Its ABT/MRK range and JNJ implied-price output are documented in `JNJ-research/lab08_peer_valuation.md`.
- **Enterprise-value multiple:** EV/EBIT, where `EV = price × disclosed diluted-share proxy + debt − cash`; then divide by FY2025 EBIT. This applies the same definition to JNJ, ABT, and MRK.

| Company | FY2025 EBIT | Cash | Debt | Source |
|---|---:|---:|---:|---|
| JNJ | 25,287 | 19,709 | 47,933 | FY2025 10-K consolidated earnings/balance sheet; EBIT is gross profit less SG&A, R&D, IPR&D impairment, and restructuring, before interest/other income |
| ABT | 8,053 | 8,900 | 12,900 | Abbott FY2025 results release / FY2025 10-K |
| MRK | 21,067 | 14,565 | 49,300 | Merck FY2025 earnings release / FY2025 10-K |

The historical share counts are disclosed weighted-average diluted shares and are a pragmatic market-cap proxy, not precise closing-date shares outstanding. This limitation is disclosed; replace them with same-date shares outstanding if a source is available before final submission.

Precise price/EPS source links and date checks are retained in `JNJ-research/lab08_peer_valuation.md`; this project package now includes that research directory so the formula table and source evidence travel together.

## Interpretation

Do not mechanically average the DCF, EV/EBIT, and P/E outputs. EV/EBIT is less directly affected by differences in financial leverage but is still affected by peer mix and definitions of EBIT. P/E is sensitive to JNJ's reported-EPS talc-reserve comparability issue. The DCF is sensitive to forecast FCFF, WACC, and terminal value.

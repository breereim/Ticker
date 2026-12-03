# JNJ valuation input audit — working analysis

Date checked: December 1–2, 2026. Frozen valuation date: September 10, 2026. This is an exploratory, AI-assisted repair record. It is **not** the capstone's required student-written, AI-off Locked Changed-Input Record. The frozen **$266.35** JNJ market reference is the *unadjusted* September 10 close in [Yahoo Finance's historical table](https://finance.yahoo.com/quote/JNJ/history/); an independent [ChartExchange historical table](https://chartexchange.com/symbol/nyse-jnj/historical) reports the same close. The September 9 $267.08 close belongs to an earlier Project 1 research version.

## Risk-free rate correction

Project 1 labeled 4.84% as the September 10, 2026 ten-year U.S. Treasury nominal par yield. The [U.S. Treasury daily table](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?page=30&type=daily_treasury_yield_curve) reports **4.84% for seven years and 4.95% for ten years** on that date. The capstone working copy uses 4.95%. The date is held fixed; this change does not claim to refresh JNJ's current market price or financial statements.

With the Project 1 beta and other inputs held fixed, WACC rises from 5.8779% to 5.9803%, and DCF value falls from $372.95 to $359.78 per diluted share. At the frozen $266.35 price, the base-case margin of safety, calculated as `1 - price / DCF value`, becomes 26.0%. These figures are reproducible with `python jnj_project1_fcff.py` from the `Capstone` folder.

## Beta evidence and stress range

Project 1 uses beta **0.24**, described only as a rounded provider estimate. The local source record does not name the provider, observation date, return interval, estimation window, or market benchmark. Therefore 0.24 remains an **unverified legacy input**, not a validated JNJ beta.

The [NYU Stern / Aswath Damodaran January 2026 U.S. industry beta table](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html) reports levered equity beta **0.91 for Healthcare Products (204 firms)** and **0.98 for Drugs (Pharmaceutical) (228 firms)**. Those sectors bracket JNJ's MedTech and medicine businesses as a *sector comparator range*. They are cross-company averages, not company-specific JNJ measurements. Their January 2026 vintage predates the frozen September 2026 valuation.

| Beta assumption | WACC with corrected Treasury rate | DCF/share | Margin of safety at $266.35 |
|---|---:|---:|---:|
| 0.24, unverified Project 1 estimate | 5.98% | $359.78 | 26.0% |
| 0.91, Healthcare Products sector proxy | 9.10% | $170.60 | -56.1% |
| 0.98, pharmaceutical sector proxy | 9.43% | $161.43 | -65.0% |

The code holds the operating forecast, 5.0% equity risk premium, debt cost, market-value weights, bridge, shares, and $266.35 price fixed across these rows. It changes only beta through CAPM and the resulting WACC. The large reversal means the 0.24 beta is the input to challenge most before any initiation decision. No sector average has silently replaced the original base assumption.

## Equity risk premium and other limits

The model's 5.0% ERP is a **student judgment**, not a sourced September 2026 market observation. As a dated comparison available before the valuation, [Damodaran's historical implied ERP table](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html) reports **4.23% for 2025**, in its January 2026 update. The 5.0% choice is 0.77 percentage points above that benchmark; the capstone must explain why it keeps or changes that buffer. The implied ERP uses a different estimation method from a long-run premium assumption, so the two values are not interchangeable.

The model uses a 4.50% JNJ note coupon as a proxy for current pre-tax borrowing cost. A coupon is not necessarily a September 2026 marginal borrowing yield; this remains a separate WACC challenge. The older Project 1 DCF research note uses $267.08 and an earlier $320.59 DCF, while the final Project 1 engine uses the September 10 $266.35 price and a linked pro-forma DCF. Keep the model versions and dates distinct.

## Decision-use implication

This repair does **not** settle the capstone action or margin-of-safety threshold. Before adopting the system for a JNJ initiation decision, obtain a dated, reproducible JNJ-specific beta estimate or explicitly defend the sector-based proxy choice, and test the ERP and debt-cost choices. The old low/high DCF cases change several inputs at once and remain unsuitable as the investment rule's downside gate. The capstone needs single named input moves and a fresh student-authored Locked Changed-Input Record committed before its designated run.

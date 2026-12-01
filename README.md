# Do published equity factors survive publication? (US size, value, momentum, profitability, investment)
**Data:** Kenneth R. French Data Library. US value-weighted long-short factors, monthly from July 1963 to the latest month available (downloaded 2026-12-01). It includes the Fama/French 5 factors (2x3) and Momentum.

**Method:** for each factor I split the sample at the year of its best-known publication. Then I compared the annualized mean return and t-statistic before and after that year. This follows McLean & Pontiff (2016), "Does Academic Research Destroy Stock Return Predictability?"

| Factor (publication) | Before: annualized mean, t | After: annualized mean, t | Decline |
|---|---|---|---|
| Size (Banz 1981) | 6.60%, t=2.53 | 0.33%, t=0.22 | 95% |
| Value (Fama & French 1992) | 5.08%, t=3.12 | 2.12%, t=1.08 | 58% |
| Momentum (Jegadeesh & Titman 1993) | 10.21%, t=4.76 | 4.50%, t=1.54 | 56% |
| Profitability (Novy-Marx 2013) | 3.22%, t=2.94 | 1.95%, t=0.82 | 39% |
| Investment (Fama & French 2015) | 3.54%, t=3.74 | -0.02%, t=-0.01 | about 100% |

## What it shows, honestly
- **Every factor earned less after publication.** The average decline was 70%, and none of the five is statistically significant afterwards (|t| < 2).
- **Caveats:**
  - The "after" windows are shorter, especially for profitability and investment, so part of the drop in t-statistics is simply less data.
  - Publication isn't the only thing that changed. Trading costs, crowding and market structure did too.
  - These are textbook long-short factors with no costs, not a strategy anyone could run as-is.
- **The question worth asking next:** does a factor's post-publication decay depend on how hard it is to arbitrage? For example, is it larger in liquid large caps than in small caps? That's the "does a published finding hold in our own setting" work their intern projects describe.

Files: `factor_decay.py` (reproducible; run `python factor_decay.py data`), `factor_decay.png`, `factor_decay.csv`.

## Reproduce
```
Download F-F_Research_Data_5_Factors_2x3_CSV.zip and F-F_Momentum_Factor_CSV.zip from the Kenneth R. French Data Library, unzip into ./data, then: python factor_decay.py data
```
Requires Python 3 with pandas, numpy, matplotlib.

## Data
Kenneth R. French Data Library (mba.tuck.dartmouth.edu/pages/faculty/ken.french), US monthly factors, downloaded 2026-12-01. Raw data not redistributed here.

---
*Independent analysis of public data by Sara Elshamy (M.S. Data Science, University of Rochester). Not affiliated with or endorsed by any company named here.*

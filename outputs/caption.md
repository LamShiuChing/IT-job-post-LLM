Are LLMs replacing software engineers? I spent a weekend on the data.

Since ChatGPT launched, Software Development postings have collapsed
in every major market. The question: is it LLMs, or is it macro?
I pulled Indeed Hiring Lab data (US, UK, CA, DE, Jan 2020 – Mar 2026),
rebased to the ChatGPT launch date, and ran three tests.

Test 1 — Software Dev vs non-tech controls (Nursing, Retail)

Change in posting index from 2022-11-30 to 2026-03-27:
  US:  SWE -75.7  |  Nursing -64.0  |  Retail -42.8
  UK:  SWE -73.6  |  Nursing -87.4  |  Retail -98.2
  CA:  SWE -71.9  |  Nursing -83.8  |  Retail -42.2
  DE:  SWE -93.3  |  Nursing  -6.9  |  Retail -40.1

If LLMs uniquely targeted SWE, Software Dev should fall harder than
Nursing and Retail everywhere. It does in US and Germany (Germany
dramatically). It doesn't in UK or Canada, where retail and nursing
fell harder. Verdict: mixed.

Test 2 — Within IT: did Software Dev fall harder than IT Ops?

Same snapshot, resliced into four IT sub-sectors: Software Dev, IT
Infrastructure & Ops, IT Systems & Solutions, Data & Analytics. If
code-gen is the mechanism, SWE should diverge from hands-on IT work.
See chart 2. Spoiler: Software Dev is the weakest line in every
country's panel.

Test 3 — Software Dev vs its own pre-ChatGPT trend

Fit a linear trend on SWE postings from Mar 2020 to Nov 2022.
Extrapolate to today. Measure the gap.

  US: -367.8 pts below trend
  UK: -290.7 pts below trend
  CA: -357.4 pts below trend
  DE: -236.6 pts below trend

Even accounting for the pre-ChatGPT trajectory, SWE hiring is
hundreds of index points under where 2020–2022 momentum pointed.

What this says, honestly:

LLMs are part of the story. Within IT, Software Dev is the weakest
sub-sector in all four countries. The pre-trend residual is enormous.

But LLMs are not the only story. The same window saw rate hikes,
the 2022–2024 tech-layoff cycle, and a reversion from the 2021
hiring bubble — all of which hit software more than nursing or
retail regardless of AI.

The honest read: a sector-wide, multi-year shift is real. A single
smoking gun is not. "AI agents replacing SWE" overclaims what this
data can show.

Caveats in bold: Indeed indexes posting volume, not hires. Sector
taxonomy is Indeed's, not mine. Linear extrapolation over three
years is fragile. Control sectors have their own labor dynamics.

Reproducible. Code + data: https://github.com/LamShiuChing/IT-job-post-LLM
Sources: Indeed Hiring Lab (CC-BY 4.0), FRED.

#dataanalysis #AI #LLM #jobmarket #softwareengineering #python

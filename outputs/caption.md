Did LLMs kill IT hiring? The data is more interesting than the headlines.

I pulled Indeed Hiring Lab data for the US, UK, Canada, and Germany
(Jan 2020 – Mar 2026) and plotted Software Development postings against
two non-tech controls: Nursing and Retail. Baseline: the day ChatGPT
launched (2022-11-30). Units: index points vs that baseline.

Where each country stood on 2026-03-27 (change from ChatGPT-day index):
- US:  Software Dev −75.7  |  Nursing −64.0  |  Retail −42.8
- UK:  Software Dev −73.6  |  Nursing −87.4  |  Retail −98.2
- CA:  Software Dev −71.9  |  Nursing −83.8  |  Retail −42.2
- DE:  Software Dev −93.3  |  Nursing  −6.9  |  Retail −40.1

I overlaid the major LLM milestones since: ChatGPT, GPT-4, Claude 3.5
Sonnet, OpenAI Codex CLI, GPT-5, Gemini 3, Claude Opus 4.7. The
post-2022 inflection is visible in every panel. Germany is the most
striking — Software Dev collapses while Nursing barely moves.

The honest caveats:
- Correlation ≠ causation. 2022–2026 also saw rate hikes, tech
  layoffs, and post-COVID mean-reversion, which hit tech harder than
  nursing or retail.
- Indeed indexes posting volume, not hires.
- Retail and Nursing have their own labor dynamics; no control is
  perfect.

The read I take away: LLMs are *part of* the IT-hiring story, not the
whole story. A sector-wide, multi-year shift is real. A single smoking
gun is not.

Code + data: https://github.com/LamShiuChing/IT-job-post-LLM
Sources: Indeed Hiring Lab (CC-BY 4.0), FRED.

#dataanalysis #AI #LLM #jobmarket #python

---

Update — v2: within IT, what collapsed and what didn't.

If LLMs specifically are eating software-engineering work, we'd expect
Software Development to fall harder than other IT sub-sectors. If it's
just macro (rate hikes, tech-layoff cycle, post-COVID normalization),
all of IT should fall together. I re-sliced the same Indeed data into
four IT sub-sectors — Software Dev, IT Infrastructure & Ops, IT Systems
& Solutions, Data & Analytics — and plotted them on a single 2×2 grid.

Stat B — Software Dev vs its own pre-ChatGPT trend line
(linear fit on 2020-03-01 → 2022-11-29, extrapolated to 2026-03-27):
- US: -367.8 pts below pre-ChatGPT trendline
- UK: -290.7 pts below pre-ChatGPT trendline
- CA: -357.4 pts below pre-ChatGPT trendline
- DE: -236.6 pts below pre-ChatGPT trendline

Stat D — AI-specific job share:
Indeed's AI-jobs share dataset was not machine-readable in a public
repo at snapshot time, so I could not cite a first-party number here.
Hiring Lab publishes AI-exposure commentary in blog form; I chose not
to cite a non-machine-readable source to keep the post reproducible.

Caveats still apply: postings ≠ hires, sub-sector taxonomy is Indeed's
not mine, linear extrapolation across 3+ years is fragile. The v2 test
narrows the hypothesis. It does not prove it.

Chart v2: outputs/linkedin_chart_v2.png in the repo.

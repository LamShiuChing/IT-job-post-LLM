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

Code + data: https://github.com/<your-handle>/it-job-market-post-llm
Sources: Indeed Hiring Lab (CC-BY 4.0), FRED.

#dataanalysis #AI #LLM #jobmarket #python

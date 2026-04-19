from datetime import date
from typing import TypedDict


class Milestone(TypedDict):
    date: date
    name: str
    labeled: bool


MILESTONES: list[Milestone] = [
    {"date": date(2022, 11, 30), "name": "ChatGPT",            "labeled": True},
    {"date": date(2023, 3, 14),  "name": "GPT-4",              "labeled": True},
    {"date": date(2023, 7, 11),  "name": "Claude 2",           "labeled": False},
    {"date": date(2023, 12, 6),  "name": "Gemini 1.0",         "labeled": False},
    {"date": date(2024, 5, 13),  "name": "GPT-4o",             "labeled": False},
    {"date": date(2024, 6, 20),  "name": "Claude 3.5 Sonnet",  "labeled": True},
    {"date": date(2025, 4, 16),  "name": "OpenAI Codex CLI",   "labeled": True},
    {"date": date(2025, 8, 7),   "name": "GPT-5",              "labeled": True},
    {"date": date(2025, 10, 15), "name": "Claude Haiku 4.5",   "labeled": False},
    {"date": date(2025, 11, 18), "name": "Gemini 3",           "labeled": False},
    {"date": date(2026, 2, 17),  "name": "Claude Sonnet 4.6",  "labeled": False},
    {"date": date(2026, 4, 16),  "name": "Claude Opus 4.7",    "labeled": True},
]

CHATGPT_LAUNCH: date = date(2022, 11, 30)


def labeled_milestones() -> list[Milestone]:
    return [m for m in MILESTONES if m["labeled"]]

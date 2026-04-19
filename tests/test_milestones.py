from datetime import date
from src.milestones import MILESTONES, labeled_milestones, CHATGPT_LAUNCH


def test_milestones_is_sorted_ascending():
    dates = [m["date"] for m in MILESTONES]
    assert dates == sorted(dates)


def test_all_milestones_have_required_fields():
    for m in MILESTONES:
        assert isinstance(m["date"], date)
        assert isinstance(m["name"], str) and m["name"]
        assert isinstance(m["labeled"], bool)


def test_chatgpt_launch_date_present():
    names = [m["name"] for m in MILESTONES]
    assert "ChatGPT" in names


def test_claude_opus_4_7_present():
    names = [m["name"] for m in MILESTONES]
    assert "Claude Opus 4.7" in names


def test_labeled_milestones_returns_only_labeled():
    labeled = labeled_milestones()
    assert all(m["labeled"] for m in labeled)
    assert len(labeled) >= 1


def test_labeled_count_is_six():
    assert len(labeled_milestones()) == 6


def test_milestone_names_are_unique():
    names = [m["name"] for m in MILESTONES]
    assert len(names) == len(set(names))


def test_chatgpt_launch_constant_matches_first_milestone():
    assert CHATGPT_LAUNCH == MILESTONES[0]["date"]

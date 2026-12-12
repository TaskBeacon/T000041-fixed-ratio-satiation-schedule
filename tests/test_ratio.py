from importlib import import_module
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
import yaml

from psyflow import BlockUnit, TaskSettings
from responders.task_sampler import TaskSamplerResponder
from src.utils import ratio_requirement_for_condition, summarizeOverall


ROOT = Path(__file__).resolve().parents[1]
BASE = yaml.safe_load((ROOT / "config/config.yaml").read_text(encoding="utf8"))


def test_block_plans():
    settings = TaskSettings.from_dict(dict(BASE["task"]))
    expected = [
        "fr10 fr5 fr10 fr10 fr10 fr5 fr5 fr20 fr5 fr5 fr5 fr20 fr20 fr10 fr20 fr10 fr20 fr20",
        "fr20 fr5 fr20 fr5 fr10 fr5 fr5 fr20 fr20 fr5 fr20 fr10 fr20 fr5 fr10 fr10 fr10 fr10",
        "fr5 fr10 fr10 fr20 fr10 fr5 fr10 fr10 fr10 fr5 fr20 fr20 fr20 fr5 fr20 fr5 fr20 fr5"
]
    for i, plan in enumerate(expected):
        b = BlockUnit(block_id=str(i), block_idx=i, settings=settings, window=None, keyboard=None)
        assert b.generate_conditions().conditions == plan.split()


def test_sampler_can_omit_work_but_advance_instructions():
    obj = TaskSamplerResponder(**yaml.safe_load((ROOT / "config/config_sampler_sim.yaml").read_text(
        encoding="utf8"))["sim"]["responder"]["kwargs"])
    obj.start_session(None, SimpleNamespace(random=lambda: 0))
    obs = SimpleNamespace(phase="work_press_01", valid_keys=["space"])
    assert obj.act(obs).key is None
    obs.phase = "instruction"
    assert obj.act(obs).key == "space"


@pytest.mark.parametrize("hit_count", [0, 2, 5])
def test_partial_completion_and_terminal_reward(monkeypatch, hit_count):
    run = import_module("src.run_trial")
    events = []

    def unit(label, *args, **kwargs):
        events.append(label)
        u = MagicMock()
        if label.startswith("work_press"):
            index = int(label[-2:])
            hit = index <= hit_count
            state = dict(hit=hit, response="space" if hit else None, rt=.2 if hit else None,
                         onset_time_global=101, flip_time=0.3*index, response_time_global=101.2 if hit else None)
            u.get_state.side_effect = state.get
        return u

    monkeypatch.setattr(run, "StimUnit", unit)
    monkeypatch.setattr(run, "set_trial_context", MagicMock())
    settings = SimpleNamespace(**BASE["task"], **BASE["timing"], triggers=BASE["triggers"]["map"],
                               run_mode="qa", subject_id="test", token_total=12)
    row = run.run_trial(None, None, settings, "fr5", MagicMock(), None, block_seed=41041)
    assert row["schedule_seed"] == 41041
    assert row["presses_completed"] == hit_count
    assert row["satiety_fraction_after"] == 1
    assert row["work_timeout"] == (hit_count < 5)
    assert row["total_tokens_after"] == settings.token_total == 12 + (hit_count == 5)
    trace = json.loads(row["press_trace_json"])
    assert len(trace) == min(5, hit_count+1)
    if hit_count == 5:
        assert events[-3:] == ["reward_delivery", "satiation_pause", "iti"]
        assert row["work_completion_s"] == pytest.approx(1.4)
    else:
        assert events[-2:] == ["timeout_feedback", "iti"]
        assert trace[-1]["rt_s"] is None and row["work_completion_s"] is None
        assert summarizeOverall([row])["mean_completion_ms"] == "—"


def test_quota_cannot_be_zero():
    with pytest.raises(ValueError):
        ratio_requirement_for_condition("fr5", SimpleNamespace(ratio_requirements={"fr5":0}))

from dataclasses import dataclass
from typing import Any

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


@dataclass
class TaskSamplerResponder:
    """Sample one space press per work window, with optional omissions."""

    continue_key: str = "space"
    rt_continue_s: float = 0.08
    no_response_rate: float = 0.05

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def on_feedback(self, fb: Feedback) -> None:
        pass

    def end_session(self) -> None:
        self._rng = None

    def act(self, obs: Observation) -> Action:
        phase = str(obs.phase or "")
        meta = {"phase": phase, "source": "task_sampler"}
        if not obs.valid_keys:
            return Action(key=None, rt_s=None, meta=meta)
        if phase == "work_press" or phase.startswith("work_press_"):
            if self._rng.random() < self.no_response_rate:
                return Action(key=None, rt_s=None, meta=meta)
            return Action(key=obs.valid_keys[0], rt_s=0.08 + self._rng.random() * 0.12, meta=meta)
        key = self.continue_key if self.continue_key in obs.valid_keys else obs.valid_keys[0]
        return Action(key=key, rt_s=self.rt_continue_s, meta=meta)

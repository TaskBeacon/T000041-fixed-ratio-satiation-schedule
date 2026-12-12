# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| Schedule | task.conditions, task.ratio_requirements | fr5, fr10, fr20 | W1964652787 | Fixed-ratio schedule concept | inferred | Counts are local design choices |
| Allocation | task.condition_weights, task.trial_per_block | 6 per ratio in each of 3 blocks | W2037578646 | Schedule comparison concept | inferred | Diagnostic profiles use one per ratio |
| Seeds | task.block_seed | 41041, 41042, 41043 | local | Reproducibility | inferred | Same across participants |
| Reward | task.reward_tokens_per_completion, task.satiation_limit | 1 token, display capped at 12 | W2167077741 | Reinforcement effects concept | inferred | A cumulative index only |
| Work | timing.work_preview_duration, timing.press_timeout | 0.6 s, 1.2 s | local | Distinguish preview from response | inferred | Deadline restarts for each press |
| Feedback | timing.reward_duration, timing.satiation_duration, timing.iti_duration | 0.9 s, 1.2 s, 0.8 s | local | State-machine timing | inferred | Omission skips satiation |
| Events | triggers.map | 1/2, 10/11, 20–23, 30–32, 40 | local | Instrumentation | inferred | See task_logic_audit.md |
| Key | task.response_key | space | local | Repeated discrete responses | inferred | One valid press per window |

The listed papers motivate the general paradigm. Specific values, layout and timing are implementation choices. The diagnostic QA timing scale is 0.3.

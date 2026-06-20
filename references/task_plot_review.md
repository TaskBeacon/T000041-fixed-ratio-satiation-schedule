# Task Plot Review

## Evidence Match

- Pass: title and construct match the Fixed-ratio Satiation Schedule.
- Pass: rows match configured fr5, fr10, and fr20 conditions.
- Pass: phase order matches README and `src/run_trial.py`: Work preview -> Work press loop -> Reward or timeout -> Satiation pause -> ITI.
- Pass: timing labels match config: 1200 ms press timeout, 900 ms reward display, 1200 ms satiation pause, 800 ms ITI.
- Pass: response mapping shows SPACE only.
- Pass: ratio requirements show 5, 10, and 20 presses.
- Pass: reward and satiety logic shows +1 token and satiety update without food imagery.

## Visual Quality

- Pass: labels and timings are readable.
- Pass: generated timeline content stays below the header band.
- Pass: fixed title and Construct subtitle are centered.
- Pass: top-right TaskBeacon logo lockup is borderless and non-overlapping.
- Pass: no generated title, logo, watermark, people, devices, or decorative scene is present.

## README Embed

- Pass: `README.md` contains `## 2. Task Flow`.
- Pass: the section embeds `![Task Flow](task_flow.png)`.
- Pass: final image is saved as `task_flow.png`; raw timeline is saved as `references/task_plot_timeline_raw.png`.

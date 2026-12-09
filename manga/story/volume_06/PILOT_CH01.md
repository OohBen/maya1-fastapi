# Volume 6, Chapter 1 pilot — gpt-image-2.6 Flare from scene descriptions

**Output:** 14 pages, 1440×2560, `chapters/v6ch01/raw/`, assembled as
`volume_06/Volume_06_ch01_pilot.pdf` (right-to-left binding) with a contact sheet.

## Pipeline
1. Storyboard draft → one short scene-description prompt per page (`chapters/v6ch01_prompts.json`,
   3.5–4.2k chars each, every balloon verified verbatim against the draft: 104 + chapter marker).
2. Reference sheets re-rendered in gpt-image-2.6 Sunburst from the old sheets: `naruto_v6`,
   `kakashi_v6`, `zetsu_v6`, `env_monument_v6` (now a morning scene — the old one was night and
   monochrome blue), and a new `medicine_bottle`.
3. Pages rendered with `render_v6.py` on Flare, high quality.
4. Independent page QA, fixes, re-render, re-check.

## Flare vs Sunburst
Same output tokens and price (~$0.075/page at 1440×2560, high). On four identical pilot pages the
two were near-identical in layout and correctness; Sunburst's lighting was marginally warmer. Flare
ran 13–16s/page against Sunburst's 37–105s. **Flare for pages; Sunburst for reference sheets**, where
its richer environments (the monument especially) matter and speed doesn't.

## Review results
First pass: 6 of 14 pages clean or acceptable, 8 needing fixes — six wrong-speaker tails, one missing
balloon, one non-blue eye, two answer-before-question pages, wrong panel counts on two pages. After
the fix pass and a second targeted pass (p05, p07), all identified defects are resolved.

## Lessons
- **Most wrong-speaker tails came from the draft**, which repeatedly places a character's balloon on
  the other character's side of the panel. Balloons now go on their speaker's side.
- **A hoisted correction loses to a contradicting panel line.** Fix the panel line itself.
- **Which eye the bang covers was mis-specified for five volumes** (text said right eye; art always
  hid the eye on the viewer's right). Art kept as canon; text corrected in the bible, the V6 hard
  locks and the V6 pipeline. State sides relative to the viewer.

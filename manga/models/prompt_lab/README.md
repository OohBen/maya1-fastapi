# Prompt lab: ch12 p04 (the council page), Dec 2026

The question: is Nano Banana 3's weak council page the model, or the prompt? And how does OpenAI's
newest image model compare on the same input?

| Render | Prompt | Result |
|---|---|---|
| gpt-image-2 (in the volume) | 20,800-char production spec | Full chamber; duplicates Koharu |
| Nano Banana 3 | same 20,800-char spec | Nearly empty room, six same-size boxes, Tsunade making a peace sign |
| Nano Banana 3, thinking=high | same spec | Room starts to fill; still flat |
| Nano Banana 3 | **3,700-char scene description** (`ch12p04_narrative.txt`) | Full oval chamber, elders, guards, depth |
| Nano Banana 3, thinking=high | scene description | Indistinguishable from medium; ~65% dearer |
| Nano Banana Pro (`gemini-3-pro-image`) | scene description | Most cinematic Google render; table rectangular, middle row order ambiguous |
| **gpt-image-2.6 Sunburst, high** | scene description + same 6 refs | **Best overall**: light shafts, packed room, every balloon exact, correct order |
| **gpt-image-2.6 Flare, high** | same | Equal to Sunburst, 16s vs 53s, same price |

## Findings

1. **The prompt was the main problem.** The production spec is ~20k characters, most of it
   prohibitions written to stop gpt-image-2's council bugs ("never a fourth filled seat, never a
   second copy…"). For Nano Banana the cheapest way to obey a wall of bans is to draw almost nobody.
   A short positive scene description — what the room looks like, who is where, one line per panel,
   the exact balloons — fixed it, and it also gave OpenAI's model its best result.
2. **The spec contradicted itself:** "EXACTLY ONE blond person exists anywhere on this page — the
   blond teen" on a page where the blonde Hokage sits at the head of the table. Fix this in
   `build_v5ch12.py` before any re-render.
3. **Thinking level** (`generationConfig.thinkingConfig.thinkingLevel`: minimal / medium / high) works
   on generateContent — verified: minimal 892 thinking tokens, high 3,713, invalid values rejected.
   High helps a bad prompt a little and a good prompt not at all.
4. **gpt-image-2 is deprecated** (shutdown Feb 10, 2027). Current OpenAI models: gpt-image-2.5 and
   2.6, each in Sunburst (detail) and Flare (fast). Quality goes up to `xhigh` and `max`.

## Cost per page, measured

| Model | Measured | Notes |
|---|---|---|
| gpt-image-2 via Replicate (volume) | $0.012 low / $0.047 med / $0.128 high | 135 of 232 volume pages were **low** |
| Nano Banana 3, 2K | ~$0.09 | $0.05 image + ~$0.035 thinking + ~$0.017 inputs; batch halves it |
| gpt-image-2.6, high, 1152×2048 | $0.094 | covered by the free OpenAI credits |

The "$0.03 per image" Nano Banana price is the 1K picture alone; a 2K page with six reference images
and thinking is about three times that.

## Recommended next step

Generate a scene-description prompt for every page from its storyboard draft
(`story/volume_05/drafts/`), not from the 20k-character builder text, and render with
gpt-image-2.6 Flare at high on the free credits.

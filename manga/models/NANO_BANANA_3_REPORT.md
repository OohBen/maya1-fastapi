# Nano Banana 3 (`gemini-nano-banana-3`) — evaluation, Dec 2026

**Verdict: a genuine contender — the first challenger that is not clearly worse than gpt-image-2.
Correctness is a tie within measurement noise; it wins on resolution, reference capacity and
refusals; gpt-image-2 currently wins on cinematic lighting.** Spent $3.78 of a $5 budget.

## Numbers

| | gpt-image-2 (current pipeline) | Nano Banana 3 (`gemini.py`) |
|---|---|---|
| Cost per page | ~$0.047 (medium) | ~$0.09 at 2K (image $0.0504 + input + thinking) |
| Output | 1152×2048 / 2160×3840 mixed | 1530×2720 uniform (4K and 8K available) |
| Reference images | ~10 in practice | up to 14 |
| Content refusals in ~35 pages | n/a | **0** — including the kiss and fight pages that tripped Muse and MAI |
| Speed | ~60s | 15–60s, parallel 5 wide with no throttling |

## Blind reviews (same chapter, same scripts, same references, labels swapped between rounds)

| | gpt-image-2 | Nano Banana 3 |
|---|---|---|
| Round 1 | 22 defects | **15** |
| Round 2 | **13** | 16 |

**gpt-image-2's ten pages were the identical files in both rounds and scored 22, then 13.** Reviewer
variance is about ±9 defects per chapter, which is larger than the gap between the models. Read this
as a tie on correctness. One chapter is not enough to separate them; a fair decision needs several
chapters scored by more than one reviewer each.

Lettering was exact in both models in both rounds: no misspellings, no doubled words, no invented
text, once the pipeline bug below was fixed.

## Where each wins

**Nano Banana 3**
- Cast discipline on crowded pages: the council page (ch12 p04) came back clean, where gpt-image-2's
  version duplicates Koharu. The Sound Four were individually recognisable on the evidence page.
- Two pale-haired men in one scene (Jiraiya and Kakashi) stayed distinct first time — the failure
  that took four rounds of prompting on Muse.
- Thought balloons, memory insets and the volume's final page, once the pipeline was right.

**gpt-image-2**
- Cinematic lighting. On the sunset page (ch01 p14) gpt-image-2 is plainly more dramatic. Nano
  Banana 3 has a fairly fixed house style — clean, bright anime cel colour — and neither a hoisted
  key-frame directive nor a style-reference image moved it much.
- Six-armed Kidōmaru: Nano Banana 3 drew two arms throughout; gpt-image-2 held six after the
  identity lock was added.

**Taste, not correctness:** Nano Banana 3's bright, soft anime finish is close to the MAI render the
owner said was "kind of what I was looking for". gpt-image-2's is darker and more painterly. Both
reviewers preferred gpt-image-2's for "cinematic", but that is the owner's call.

## Pipeline lessons (all now in `gemini.py`)

1. **Caption every reference inline, immediately before its image** (Gemini accepts interleaved
   text and images).
2. **The binding-stripper bug.** The regex that removed each "Image N is the … REFERENCE" paragraph
   from the page ran to the end of the string on the last one, so the WHOLE page script was sent as
   the caption of the final reference image. Dialogue-heavy pages survived; the quiet final page
   dropped its four thought balloons three times and invented plot-changing dialogue once. Fixed and
   audited on all 232 pages: 0 caption misalignments, 0 pages losing dialogue.
3. **Hoist load-bearing rules into a header**: background colour, eye state, reading order, an exact
   text manifest, and the page's own lighting line.
4. **Never state a rule the page doesn't need.** The Sharingan paragraph opened every header; two
   pages whose spec said "blue left eye" came back red. Making it conditional fixed both.
5. **Bind props named in prose.** Most ch05 pages describe the gunbai but never bind its sheet, so
   its shape drifted (same failure class as the eye). Props are now bound automatically.
6. **Name thoughts in the tail rule.** "Every balloon has a spike tail" contradicted tail-less
   thought balloons, and the model resolved it by deleting them.

## Spec bugs found along the way (fixed for every model)

- ch07 p13: "the punch folds the guard and launches him", on a page where "guard" means a Sound Four
  member. gpt-image-2 and Nano Banana 3 inverted who hit the wall identically.

## Not yet tested

- A second chapter, especially a fight-heavy one, to break the tie.
- Batch mode, which halves the price (~$0.045/page at 2K) if overnight turnaround is acceptable.
- Gunbai shape is still unstable on some pages even with its sheet bound.

## Using it

    GEMINI_API_KEY=... in manga/.env
    python3 -c "import sys; sys.path.insert(0,'manga'); import gemini, genlib; \
      parts,_ = gemini.page_parts('ch05','p04', style=genlib.STYLE_ANIME_KEYFRAME); \
      open('out.png','wb').write(gemini.generate(parts)[0])"

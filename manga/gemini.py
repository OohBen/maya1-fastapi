"""Gemini image backend (Nano Banana 3, models/gemini-nano-banana-3) + page prompt assembly.

Carries forward what the Muse and MAI evaluations taught, as code rather than notes:
  * Reference images are captioned INLINE: each caption sits immediately before its own picture.
    With an unlabelled reference array, binding relied on "Image {i} is..." text thousands of
    characters away, and two pale-haired men fused into one character.
  * Multi-state reference sheets are swapped for single-state crops (a four-eye progression
    sheet containing a BLUE eye is why the Sharingan kept coming back blue).
  * Load-bearing locks (eye state, panel count, cast) are hoisted into a header at the top;
    buried at 36% of a 20k-character prompt they were ignored.
  * Balloon tails are described positively; naming the defect anchored the model on it.
"""
import base64
import io
import json
import pathlib
import re
import sys
import time

import requests
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
KEY = next(l.split("=", 1)[1].strip() for l in (HERE / ".env").read_text().splitlines()
           if l.startswith("GEMINI_API_KEY"))
MODEL = "gemini-nano-banana-3"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
LOG = HERE / "models" / "gemini_spend.json"
# USD per token, filled from the published price sheet; None = not yet known (tokens still logged)
# aistudio.google.com/docs/models/gemini-nano-banana-3, standard tier (Dec 2026). Batch is half.
# A 2K output image is 1,680 tokens = $0.0504; a 1K is $0.0336; 4K $0.113.
PRICE_IN = 1.50e-6            # text/image input
PRICE_OUT_IMAGE = 30.00e-6    # image output
PRICE_THOUGHT = 7.50e-6       # text and thinking output

SINGLE_STATE = {"sharingan_progression": "eye_3tomoe"}
# props named in prose that must be bound to a sheet even when the builder forgot to
PROPS = [
    (r"\bgunbai\b", "gunbai_v4",
     "THIS IMAGE IS THE PROP REFERENCE for the war fan (gunbai): a large ROUND dark-purple fan with "
     "a bandaged handle and a chain. Its face bears an Uzumaki spiral and the Uchiha crest. It is "
     "ALWAYS this round fan shape — never a guitar, peanut, figure-eight or split shape:"),
]

RTL = ("READING ORDER IS RIGHT TO LEFT. PANEL 1 is the TOP-RIGHT panel; panel numbers increase "
       "LEFTWARD across each row before dropping a row. Within a row a lower-numbered panel is "
       "ALWAYS further right. Inside one panel the balloon read first sits further RIGHT or HIGHER. ")
LETTER = ("LETTERING: every balloon's text is spelled exactly as given and drawn ONCE — no word "
          "printed twice over itself, no ghosting, no dropped words. Every listed balloon appears, "
          "and NO other text is added: never invent dialogue, captions or thoughts. ")
TAILS = ("BALLOON SHAPE: a SPEECH balloon is a clean opaque white oval with a SOLID BLACK OUTLINE; "
         "its tail is a SHORT SOLID TRIANGULAR SPIKE that is part of the outline, wide where it "
         "leaves the balloon and narrowing to a point at the speaker's mouth. A THOUGHT balloon "
         "(any balloon the page calls a thought, or tail-less) is a soft scalloped CLOUD with NO "
         "spike, trailed by two or three small bubbles toward the thinker — and it is LETTERED and "
         "MUST APPEAR exactly like speech; never drop a thought because it has no tail. ")
CAST = ("CAST DISCIPLINE: each named character appears EXACTLY ONCE per panel and is never "
        "duplicated anywhere on the page. Draw exactly the panel count specified. ")
EYE = ("EYE STATE IS LOAD-BEARING: wherever the page says a character's visible eye holds the "
       "ORDINARY ACTIVE THREE-TOMOE SHARINGAN, it is a BLOOD-RED iris, black pupil and THREE black "
       "comma-shaped tomoe evenly spaced — exactly the eye reference image supplied. Never blue, "
       "never grey, never a plain red disc, at every scale. ")
EYE_PLAIN = ("EYES: on this page no character's eye is a Sharingan. The blond young man's visible left "
             "eye is plain BLUE with a round black pupil — never red, never any pattern. ")
ANTI_PALE = ("TWO DIFFERENT MEN ON THIS PAGE HAVE PALE HAIR AND MUST NOT BE FUSED. (1) THE SAGE: old, "
 "big and heavy-set; a HUGE LONG WHITE MANE past his shoulders; TWO RED STRIPES down his cheeks; a "
 "forehead plate with TWO HORNS and the character for OIL; a RED SLEEVELESS HAORI over a GREEN "
 "kimono; NO mask, NO flak vest. (2) THE MASKED MAN: younger and lean; SHORT SPIKY SILVER hair; a "
 "DARK CLOTH MASK over nose and mouth; a plain LEAF plate SLANTED over his left eye; a GREEN FLAK "
 "VEST over navy sleeves; NO stripes, NO horns, NO oil character. ")
STRUCTURE = ("Finish: every panel finished to the same level — backgrounds fully coloured with the "
 "same finish, line quality and black weight as the characters, lit by the same source. Never "
 "leave a background as pale sepia, grey or uncoloured line-sketch. A panel MAY deliberately drop "
 "its background for one flat colour field, a black void, screentone or speed lines. Avoid "
 "photorealism, 3D/CGI, oil paint, watermarks and signatures. ")


# Placed at the end of the prompt, the background rule was ignored and NB3 drew every town as grey
# uncoloured line-sketch behind coloured figures — the "colouring book" look the owner rejected.
BG = ("BACKGROUNDS ARE IN FULL COLOUR: every building, street, sky, wall and interior is painted in "
      "full saturated colour, lit by the same light as the characters, with the same finish and "
      "line weight. A background is NEVER grey, monochrome, sepia, pencil-sketch or uncoloured "
      "line-art behind coloured figures. ")


def hoist(desc):
    """Pull the load-bearing locks out of the page body so they can be restated up front."""
    keys = ("tomoe", "Sharingan", "Mangeky", "panels.", "PANELS", "ONLY the following",
            "no other character", "eye is", "eyes are", "Lighting:", "THOUGHT", "tail-less",
            "TAIL-LESS")
    out, seen = [], set()
    for sent in re.split(r'(?<=\. )', desc):
        s = sent.strip()
        if 8 < len(s) < 420 and any(k in s for k in keys) and s[:60] not in seen:
            seen.add(s[:60])
            out.append(s)
    return " ".join(out[:10])


def page_prompt(chapter, pid):
    """Rebuild a page's exact production prompt pieces from its builder, without running it."""
    sys.path[:0] = [str(HERE), str(HERE / "chapters"), str(HERE / "refs")]
    path = HERE / "chapters" / f"build_v5{chapter}.py"
    src = path.read_text()
    src = src[:src.index("if __name__")]
    ns = {"__name__": "notmain", "__file__": str(path)}
    exec(compile(src, path.name, "exec"), ns)
    from genlib import SPLASH, STAGING, STYLE
    _, want, desc, refs, quality = next(p for p in ns["PAGES"] if p[0] == pid)
    stage = SPLASH if want.get("panels") == 1 else STAGING
    return desc, stage, STYLE, refs, quality


# The first blind review called the key-frame renders "clean, polished TV-anime colour… generic and
# flat, little cinematic lighting" — the style text sat at the very end of the prompt, the same
# place every other ignored rule had been. This restates its load-bearing half up front.
KEYFRAME = ("RENDER EVERY PANEL AS A CINEMATIC ANIME KEY FRAME — the single best-animated frame of "
            "the scene, not ordinary TV-episode colour. Each panel has ONE strong directional light "
            "source: figures get a bright RIM LIGHT on the edge facing it and a hard CAST SHADOW on "
            "the far side; characters are shaded in three to four tones (highlight, base, shadow, "
            "deep shadow), never one flat fill. Backgrounds are painted plates with depth haze, "
            "light falling through the air, and a deliberate colour mood per scene. ")


def page_parts(chapter, pid, style=None, pale=False, eye="eye_3tomoe", keyframe=False,
               style_ref=None):
    """Interleaved text/image parts for one page: captioned refs, hard constraints, then the page."""
    desc, stage, base_style, refs, tier = page_prompt(chapter, pid)
    B = r'Image \{?\d+\}? is the [A-Z][A-Z ]*REFERENCE'
    paras = re.findall(rf'({B}.*?(?:white background[^.]*\.|empty of people\.|eye is active\.|(?={B})))',
                       desc, re.S)
    body = desc
    for p in paras:
        body = body.replace(p, "")
    caps = [re.sub(r'^Image \{?\d+\}? is the ', 'THIS IMAGE IS THE ', p).strip() for p in paras]
    if len(caps) < len(refs):   # an unterminated last binding: keep its text in the body, label it
        caps += [None] * (len(refs) - len(caps))
    parts = [("text", "Draw ONE finished manga page, PORTRAIT 9:16. First study these reference "
              "images. Each caption describes the image IMMEDIATELY AFTER it. These are different "
              "people and must never blend: never give one character another's hair, mask, vest, "
              "headband or facial markings.\n")]
    if style_ref:   # show the look instead of describing it — style only, never content
        parts.append(("text", "THIS IMAGE IS THE ART STYLE REFERENCE ONLY. Match its RENDERING: "
                      "lighting, colour grading, shading depth, atmosphere and painted-background "
                      "finish. Do NOT copy its characters, panel layout, composition, setting or "
                      "content — those come only from the page described below:"))
        parts.append(("image", str(style_ref)))
    for i, r in enumerate(refs):
        stem = pathlib.Path(r).stem
        p = HERE / "refs" / "images" / f"{SINGLE_STATE.get(stem, stem)}.png"
        if p.exists():
            parts.append(("text", caps[i] or f"THIS IMAGE IS THE REFERENCE for {stem.replace('_', ' ')}:"))
            parts.append(("image", str(p)))
    bound = {pathlib.Path(r).stem for r in refs}
    for word, sheet, cap in PROPS:
        sp = HERE / "refs" / "images" / f"{sheet}.png"
        if re.search(word, desc, re.I) and not any(sheet.split("_")[0] in b for b in bound) and sp.exists():
            parts.append(("text", cap))
            parts.append(("image", str(sp)))
    ep = HERE / "refs" / "images" / f"{eye}.png"
    if eye and ep.exists() and ("tomoe" in desc or "Sharingan" in desc):
        parts.append(("text", "THIS IMAGE IS THE EYE DESIGN for the ordinary active three-tomoe "
                      "Sharingan: blood-red iris, black pupil, three black comma tomoe:"))
        parts.append(("image", str(ep)))
    head = ("\n=== HARD CONSTRAINTS (these override anything later) ===\n"
            + (KEYFRAME if keyframe else "") + BG + (ANTI_PALE if pale else "")
            + (EYE if re.search(r"Sharingan|tomoe", desc) else EYE_PLAIN) + RTL + LETTER + TAILS + CAST + hoist(desc)
            + "\n")
    lines = re.findall(r'(?:reading|containing only the words|reads?)[:]?\s*"([^"]{1,300})"', body)
    if lines:
        head += ("EXACT TEXT MANIFEST — the ONLY words that may appear anywhere on this page are these "
                 f"{len(lines)} lines, lettered verbatim in capitals, each exactly once. Do not "
                 "paraphrase, translate, shorten, extend or invent ANY other words, captions, "
                 "thoughts or sound effects:\n" + "\n".join(f'  {i+1}. "{t}"' for i, t in enumerate(lines))
                 + "\n")
    light = re.findall(r'Lighting:[^.]*\.', body)
    if light:   # time of day stated once, near the top, so a line of dialogue can't override it
        head += "TIME OF DAY AND LIGHT FOR THIS PAGE: " + light[0] + "\n"
    head += "=== NOW DRAW THE PAGE ===\n"
    parts.append(("text", head + body + " " + stage + " " + (style or STRUCTURE)))
    return parts, tier


def _img_part(path, edge=1024):
    im = Image.open(path).convert("RGB")
    im.thumbnail((edge, edge), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, format="JPEG", quality=88)
    return {"inlineData": {"mimeType": "image/jpeg", "data": base64.b64encode(b.getvalue()).decode()}}


def _cost(usage):
    if PRICE_OUT_IMAGE is None:
        return None
    img_out = sum(d["tokenCount"] for d in usage.get("candidatesTokensDetails", [])
                  if d.get("modality") == "IMAGE")
    return (usage.get("promptTokenCount", 0) * (PRICE_IN or 0)
            + img_out * PRICE_OUT_IMAGE
            + usage.get("thoughtsTokenCount", 0) * (PRICE_THOUGHT or 0))


def _log(tag, usage, cost):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    d = json.loads(LOG.read_text()) if LOG.exists() else {"runs": []}
    d["runs"].append({"tag": tag, "usage": usage, "cost": cost})
    LOG.write_text(json.dumps(d, indent=1))


def spent():
    if not LOG.exists():
        return 0.0
    return sum(r["cost"] or 0 for r in json.loads(LOG.read_text())["runs"])


def generate(parts, tag="untagged", aspect="9:16", size="2K", tries=4, timeout=900,
             thinking=None, model=None):
    """parts: [("text", str) | ("image", path)] in reading order. Returns (png_bytes, usage)."""
    body = {"contents": [{"parts": [{"text": v} if k == "text" else _img_part(v) for k, v in parts]}],
            "generationConfig": {"responseModalities": ["IMAGE"],
                                 "imageConfig": {"aspectRatio": aspect, "imageSize": size}}}
    if thinking:   # "minimal" | "medium" (default) | "high" — verified: high ~4x the thinking tokens
        body["generationConfig"]["thinkingConfig"] = {"thinkingLevel": thinking}
    url = URL if not model else f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    t0 = time.time()
    for attempt in range(1, tries + 1):
        r = requests.post(url, params={"key": KEY}, json=body, timeout=timeout)
        if r.status_code == 200:
            d = r.json()
            cand = (d.get("candidates") or [{}])[0]
            img = next((p["inlineData"]["data"] for p in cand.get("content", {}).get("parts", [])
                        if "inlineData" in p), None)
            if img:
                break
            why = cand.get("finishReason") or d.get("promptFeedback")
            if attempt < tries:
                print(f"  [{tag}] no image ({why}), retry {attempt}")
                continue
            raise RuntimeError(f"no image returned: {why}")
        if r.status_code in (429, 500, 503) and attempt < tries:
            time.sleep(8 * attempt)
            continue
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    usage = d.get("usageMetadata", {})
    cost = _cost(usage)
    _log(tag, usage, cost)
    png = base64.b64decode(img)
    c = f"${cost:.4f}" if cost is not None else f"{usage.get('totalTokenCount')} tok"
    print(f"  [{tag}] {time.time()-t0:.0f}s  {Image.open(io.BytesIO(png)).size}  {c}")
    return png, usage

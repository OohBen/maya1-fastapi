"""Render a Volume 6 chapter from scene-description prompts with gpt-image-2.6.

Prompts live in chapters/v6chNN_prompts.json (one short scene description per page, written from
the storyboard draft). Each page's reference sheets are captioned in the prompt text in the same
order they are attached, so the model knows which picture is whom.
"""
import json
import pathlib
import sys
import concurrent.futures as cf

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import openai_img as oi  # noqa: E402

R = HERE / "refs" / "images"
REFS = {
    "naruto_v6": (R / "naruto_v6.png",
                  "THE BLOND YOUNG MAN, Naruto: long straight blond hair; his long blond bang hides his LEFT eye — when he faces the viewer the hidden eye is on the VIEWER'S RIGHT and his one visible eye, plain blue, is on the viewer's left; in a profile facing the viewer's left we see the hair-covered side of his face; plain black long-sleeved shirt with a small red spiral, bare hands, "
                  "no headband"),
    "kakashi": (R / "kakashi_v6.png",
                "THE MASKED SILVER-HAIRED MAN, Kakashi: spiky silver hair, dark cloth mask, forehead "
                "protector slanted over his left eye, his one visible eye DARK GREY, green flak vest"),
    "zetsu": (R / "zetsu_v6.png",
              "THE PLANT CREATURE, Zetsu: split down the middle, WHITE half on the viewer's LEFT and "
              "BLACK half on the viewer's RIGHT when seen from the front, green leaf shell around the "
              "head, yellow eyes"),
    "env_monument": (R / "env_monument_v6.png",
                     "THE PLACE: the Hokage Monument on a clear morning — the bare stone ledge along "
                     "the top of the cliff beside the five carved faces, the village below in haze "
                     "(use its architecture and light, not its camera angle)"),
    "medicine_bottle": (R / "medicine_bottle.png",
                        "THE MEDICINE BOTTLE: a small dark amber glass bottle with a cork stopper and "
                        "no label"),
}


def page_prompt(page):
    lines = [f"image {i+1} is {REFS[r][1]}" for i, r in enumerate(page["refs"])]
    head = "Reference images, in order: " + "; ".join(lines) + ".\n\n"
    return head + page["prompt"], [str(REFS[r][0]) for r in page["refs"]]


def render(chapter, pids=None, model="gpt-image-2.6-flare", quality="high",
           size="1440x2560", outdir=None, workers=5, tag=""):
    pages = json.loads((HERE / "chapters" / f"v6{chapter}_prompts.json").read_text())
    if pids:
        pages = [p for p in pages if p["pid"] in pids]
    out = pathlib.Path(outdir or HERE / "chapters" / f"v6{chapter}" / "raw")
    out.mkdir(parents=True, exist_ok=True)

    def one(page):
        dest = out / f"{page['pid']}.png"
        if dest.exists() and dest.stat().st_size > 0:
            return f"[skip] {page['pid']}"
        prompt, refs = page_prompt(page)
        try:
            png, _ = oi.generate(prompt, refs=refs, model=model, quality=quality, size=size,
                                 tag=f"v6{chapter}{page['pid']}{tag}")
        except Exception as e:
            return f"[FAIL] {page['pid']}: {str(e)[:160]}"
        tmp = dest.with_suffix(".png.part")
        tmp.write_bytes(png)
        tmp.replace(dest)
        return f"[ok] {page['pid']}"

    with cf.ThreadPoolExecutor(workers) as ex:
        for line in ex.map(one, pages):
            print(line)
    print(f"openai spend total ${oi.spent():.3f}")


if __name__ == "__main__":
    render(sys.argv[1], pids=sys.argv[2:] or None)

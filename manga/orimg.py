"""OpenRouter Images API backend (used here for Microsoft MAI-Image-2.6 / 2.6-flash).

POST /api/v1/images takes aspect_ratio (9:16 is our page shape) and up to 5 input_references.
usage.cost is the real USD charge, so spend is measured rather than estimated.
"""
import base64
import io
import json
import pathlib
import time

import requests
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
KEY = next(l.split("=", 1)[1].strip() for l in (HERE / ".env").read_text().splitlines()
           if l.startswith("OPENROUTER_API_KEY"))
URL = "https://openrouter.ai/api/v1/images"
MAX_REFS = 5
LOG = HERE / "models" / "or_mai_spend.json"


def _log(cost, tag):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    d = json.loads(LOG.read_text()) if LOG.exists() else {"cost": 0.0, "n": 0, "runs": []}
    d["cost"] += cost
    d["n"] += 1
    d["runs"].append({"tag": tag, "cost": cost})
    LOG.write_text(json.dumps(d, indent=1))
    return d["cost"]


def spent():
    return json.loads(LOG.read_text())["cost"] if LOG.exists() else 0.0


def _ref(path, edge=768):
    im = Image.open(path).convert("RGB")
    im.thumbnail((edge, edge), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, format="JPEG", quality=85)
    return {"type": "image_url",
            "image_url": {"url": "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()}}


def generate(prompt, refs=(), model="microsoft/mai-image-2.6-flash",
             aspect="9:16", tag="untagged", timeout=900, tries=3):
    refs = list(refs)
    if len(refs) > MAX_REFS:                      # endpoint caps at 5
        env = [r for r in refs if pathlib.Path(r).stem.startswith("env_")]
        chars = [r for r in refs if r not in env]
        refs = (chars + env)[:MAX_REFS]           # identity beats scenery
    body = {"model": model, "prompt": prompt, "n": 1, "aspect_ratio": aspect}
    if refs:
        body["input_references"] = [_ref(r) for r in refs]
    t0 = time.time()
    for attempt in range(1, tries + 1):
        r = requests.post(URL, headers={"Authorization": f"Bearer {KEY}",
                                        "Content-Type": "application/json"},
                          json=body, timeout=timeout)
        if r.status_code == 200:
            break
        if r.status_code in (429, 502) and attempt < tries:
            time.sleep(5 * attempt)
            continue
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:300]}")
    d = r.json()
    cost = float(d.get("usage", {}).get("cost") or 0)
    total = _log(cost, tag)
    img = base64.b64decode(d["data"][0]["b64_json"])
    print(f"  [{tag}] {time.time()-t0:.0f}s  {len(img)//1024}KB  ${cost:.4f}  (run total ${total:.2f})")
    return img, cost

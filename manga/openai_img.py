"""OpenAI image backend (gpt-image-2.6 Sunburst / Flare), direct API.

The key is injected by the session's network proxy, so the Authorization header here is a
placeholder that the proxy overwrites. References go through /v1/images/edits as repeated
image[] parts; captions for them live in the prompt text, in the same order.
"""
import base64
import io
import json
import pathlib
import time

import requests
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
H = {"Authorization": "Bearer proxy-injected"}
LOG = HERE / "models" / "openai_spend.json"
# developers.openai.com/api/docs/pricing, Dec 2026: same token rates for 2.5/2.6 Sunburst/Flare
PRICE = {"text_in": 5.00e-6, "image_in": 8.00e-6, "image_out": 30.00e-6}


def _cost(u):
    ind = u.get("input_tokens_details", {})
    return (ind.get("text_tokens", 0) * PRICE["text_in"]
            + ind.get("image_tokens", 0) * PRICE["image_in"]
            + u.get("output_tokens", 0) * PRICE["image_out"])


def _log(tag, model, quality, u, cost):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    d = json.loads(LOG.read_text()) if LOG.exists() else {"runs": []}
    d["runs"].append({"tag": tag, "model": model, "quality": quality, "usage": u, "cost": cost})
    LOG.write_text(json.dumps(d, indent=1))


def spent():
    return sum(r["cost"] for r in json.loads(LOG.read_text())["runs"]) if LOG.exists() else 0.0


def _ref(path, edge=1024):
    im = Image.open(path).convert("RGB")
    im.thumbnail((edge, edge), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, format="PNG")
    return b.getvalue()


def generate(prompt, refs=(), model="gpt-image-2.6-sunburst", quality="high",
             size="1152x2048", tag="untagged", timeout=900, tries=3):
    t0 = time.time()
    for attempt in range(1, tries + 1):
        if refs:
            files = [("image[]", (pathlib.Path(r).name, _ref(r), "image/png")) for r in refs]
            data = {"model": model, "prompt": prompt, "size": size, "quality": quality}
            r = requests.post("https://api.openai.com/v1/images/edits", headers=H,
                              data=data, files=files, timeout=timeout)
        else:
            r = requests.post("https://api.openai.com/v1/images/generations",
                              headers={**H, "Content-Type": "application/json"},
                              json={"model": model, "prompt": prompt, "size": size,
                                    "quality": quality}, timeout=timeout)
        if r.status_code == 200:
            break
        if r.status_code in (429, 500, 502, 503) and attempt < tries:
            time.sleep(10 * attempt)
            continue
        raise RuntimeError(f"HTTP {r.status_code}: {r.text[:400]}")
    d = r.json()
    u = d.get("usage", {})
    cost = _cost(u)
    _log(tag, model, quality, u, cost)
    png = base64.b64decode(d["data"][0]["b64_json"])
    print(f"  [{tag}] {time.time()-t0:.0f}s  {Image.open(io.BytesIO(png)).size}  ${cost:.4f}"
          f"  (out {u.get('output_tokens')} tok)")
    return png, u

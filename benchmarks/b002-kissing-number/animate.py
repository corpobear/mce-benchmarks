#!/usr/bin/env python3
"""GIF for B002 from executed results."""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from tools.common import load_json  # noqa: E402

HERE = Path(__file__).resolve().parent
BG, FG, ACCENT, OK, WARN = (10, 14, 22), (230, 235, 245), (80, 180, 200), (90, 200, 140), (220, 120, 90)


def _font(size: int):
    for name in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if Path(name).exists():
            return ImageFont.truetype(name, size=size)
    return ImageFont.load_default()


def _frame(lines):
    img = Image.new("RGB", (1080, 1080), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, 1080, 54):
        d.line([(x, 0), (x, 1080)], fill=(18, 24, 36))
    y = 60
    d.text((60, y), "AxioVect · MCE Benchmarks", fill=ACCENT, font=_font(36))
    y += 50
    d.text((60, y), "axiovect.com", fill=(140, 160, 180), font=_font(22))
    y += 70
    for text, color in lines:
        d.text((60, y), text, fill=color, font=_font(28))
        y += 44
    d.text((60, 1000), "Standalone reference — NOT proprietary MCE", fill=(150, 160, 175), font=_font(20))
    return img


def main() -> int:
    verify = load_json(HERE / "results" / "verify.json")
    if verify.get("verdict") != "EXACT_IDENTITY_VERIFIED":
        print("Refusing to animate unverified results", file=sys.stderr)
        return 1
    adv = load_json(HERE / "results" / "adversarial.json") if (HERE / "results" / "adversarial.json").exists() else {}
    pw = verify["tests"]["pairwise"]
    frames = [
        _frame([("B002 · Kissing number dim 11", FG), ("Source: AlphaEvolve / arXiv:2506.13131", FG), ("Claim: K(11) ≥ 593 (finite construction)", FG)]),
        _frame([(f"Vectors: {verify['tests']['basic']['count']} unique in 11D", OK), (f"Pairs checked: {pw['pair_count']}", OK), (f"Safety margin: {pw['safety_margin']}", OK), (f"Verdict: {verify['verdict']}", OK)]),
        _frame([("Adversarial: +1 on closest-pair coords", FG), (f"Detected: {adv.get('adversarial', {}).get('detected')}/11", OK), ("Schematic: exact integer geometry", WARN)]),
        _frame([("Limitation: not optimality of K(11)", WARN), ("MCE runtime eval: NOT_RUN", FG)]),
    ]
    out = HERE / "results" / "b002-kissing-number.gif"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=1600, loop=0, optimize=True)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

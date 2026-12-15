#!/usr/bin/env python3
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
    p = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(str(p), size=size) if p.exists() else ImageFont.load_default()


def _frame(lines):
    img = Image.new("RGB", (1080, 1080), BG)
    d = ImageDraw.Draw(img)
    y = 60
    d.text((60, y), "AxioVect · MCE Benchmarks", fill=ACCENT, font=_font(36))
    y += 120
    for text, color in lines:
        d.text((60, y), text, fill=color, font=_font(28))
        y += 44
    d.text((60, 1000), "Standalone reference — NOT proprietary MCE", fill=(150, 160, 175), font=_font(20))
    return img


def main() -> int:
    verify = load_json(HERE / "results" / "verify.json")
    if verify.get("verdict") != "EXACT_IDENTITY_VERIFIED":
        print("Refusing fabricated animation", file=sys.stderr)
        return 1
    adv = load_json(HERE / "results" / "adversarial.json") if (HERE / "results" / "adversarial.json").exists() else {}
    a = adv.get("adversarial", {})
    frames = [
        _frame([("B003 · Rank-48 ⟨4,4,4⟩ matmul", FG), ("Source: AlphaEvolve notebook", FG)]),
        _frame([(f"Tensor matches: {verify['tests']['tensor_entries_matched']}/4096", OK), (f"Coeffs: {verify['tests']['coefficient_count']}", OK), (f"Verdict: {verify['verdict']}", OK)]),
        _frame([(f"Coeff corruptions: {a.get('coeff_corruptions_detected')}/2304", OK), (f"Removed terms: {a.get('rank_one_removals_detected')}/48", OK)]),
        _frame([("No global rank / speed claims", WARN), ("MCE runtime eval: NOT_RUN", FG)]),
    ]
    out = HERE / "results" / "b003-matrix-multiplication.gif"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=1600, loop=0, optimize=True)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

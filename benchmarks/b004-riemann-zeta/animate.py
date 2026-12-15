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
        d.text((60, y), text[:70], fill=color, font=_font(26))
        y += 42
    d.text((60, 1000), "Standalone reference — NOT proprietary MCE", fill=(150, 160, 175), font=_font(20))
    return img


def main() -> int:
    verify = load_json(HERE / "results" / "verify.json")
    if verify.get("verdict") not in {"FINITE_DOMAIN_PASS", "EXACT_IDENTITY_VERIFIED", "NUMERICALLY_REPRODUCED"}:
        print("Refusing fabricated animation", file=sys.stderr)
        return 1
    domain = verify["tests"]["domain"]
    constants = verify["tests"]["constants"]
    adv = load_json(HERE / "results" / "adversarial.json") if (HERE / "results" / "adversarial.json").exists() else {}
    frames = [
        _frame([("B004 · Riemann zeta finite checks", FG), ("Source: Anthropic/Claude manuscript", FG), ("Lemmas 3.2 & 5.6", FG)]),
        _frame([(f"Domain pairs: {domain['admissible_pairs']}", OK), (f"Eq.(3.1) violations: {domain['violations']}", OK), (f"R(ψ_MT) error: {constants['R_psiMT_abs_error'][:18]}", OK)]),
        _frame([(f"Modified inequalities rejected: {adv.get('adversarial', {}).get('all_rejected')}", OK), (f"Counterexamples: {adv.get('adversarial', {}).get('total_counterexamples')}", OK)]),
        _frame([("NOT a proof of RH / full Theorem A", WARN), ("MCE runtime eval: NOT_RUN", FG), ("New domain — not tuned to prior counts", WARN)]),
    ]
    out = HERE / "results" / "b004-riemann-zeta.gif"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=1600, loop=0, optimize=True)
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

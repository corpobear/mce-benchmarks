#!/usr/bin/env python3
"""Generate a social-optimized GIF from executed B001 results (no fabricated verdicts)."""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.common import load_json  # noqa: E402

HERE = Path(__file__).resolve().parent
BG = (10, 14, 22)
FG = (230, 235, 245)
ACCENT = (80, 180, 200)
WARN = (220, 120, 90)
OK = (90, 200, 140)


def _font(size: int):
    for name in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ):
        if Path(name).exists():
            return ImageFont.truetype(name, size=size)
    return ImageFont.load_default()


def _frame(lines: list[tuple[str, tuple[int, int, int]]], size=(1080, 1080)) -> Image.Image:
    img = Image.new("RGB", size, BG)
    draw = ImageDraw.Draw(img)
    # subtle grid
    for x in range(0, size[0], 54):
        draw.line([(x, 0), (x, size[1])], fill=(18, 24, 36))
    for y in range(0, size[1], 54):
        draw.line([(0, y), (size[0], y)], fill=(18, 24, 36))
    title_font = _font(36)
    body = _font(28)
    y = 60
    draw.text((60, y), "AxioVect · MCE Benchmarks", fill=ACCENT, font=title_font)
    y += 50
    draw.text((60, y), "axiovect.com", fill=(140, 160, 180), font=_font(22))
    y += 70
    for text, color in lines:
        draw.text((60, y), text, fill=color, font=body)
        y += 44
    draw.text(
        (60, size[1] - 80),
        "Standalone reference verification — NOT proprietary MCE runtime",
        fill=(150, 160, 175),
        font=_font(20),
    )
    return img


def main() -> int:
    verify = load_json(HERE / "results" / "verify.json")
    adv_path = HERE / "results" / "adversarial.json"
    adv = load_json(adv_path) if adv_path.exists() else {}
    if verify.get("verdict") not in {"EXACT_IDENTITY_VERIFIED", "FINITE_DOMAIN_PASS", "NUMERICALLY_REPRODUCED"}:
        print("Animation requires a successful verify verdict; refusing to fabricate.", file=sys.stderr)
        return 1

    tests = verify.get("tests", {})
    adv_m = adv.get("adversarial", {})
    frames = [
        _frame(
            [
                ("B001 · Wall D(2) twisted Fox matrix", FG),
                ("Source: OpenAI Math preprint · Eq. (15)", FG),
                ("Claim: 4×5 matrix over Q(ω), ω²+ω+1=0", FG),
            ]
        ),
        _frame(
            [
                ("Independent Fox reconstruction", FG),
                (f"Entry matches: {tests.get('entry_matches')}/{tests.get('entry_total')}", OK),
                (f"Minor Eq.(16) nonzero: {tests.get('minor', {}).get('nonzero')}", OK),
                (f"Verdict: {verify.get('verdict')}", OK),
            ]
        ),
        _frame(
            [
                ("Adversarial: +1 per matrix entry", FG),
                (f"Detected: {adv_m.get('detected')}/{adv_m.get('generated_invalid')}", OK if adv_m else WARN),
                ("Oracle: independent Fox rebuild", FG),
                ("Schematic: matrix identity check (not topology proof)", WARN),
            ]
        ),
        _frame(
            [
                ("Limitations", WARN),
                ("· Not a full D(2) theorem proof", FG),
                ("· MCE runtime eval: NOT_RUN", FG),
                ("Scientific integrity > marketing", ACCENT),
            ]
        ),
    ]
    out = HERE / "results" / "b001-wall-d2.gif"
    frames[0].save(
        out,
        save_all=True,
        append_images=frames[1:],
        duration=1600,
        loop=0,
        optimize=True,
    )
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

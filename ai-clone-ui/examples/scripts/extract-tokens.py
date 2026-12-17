#!/usr/bin/env python3
"""Ekstrak design token dari berkas CSS.

Baca variabel :root dan nilai literal warna, font, spacing, radius,
dan shadow, lalu tulis tokens.json dan tokens.css.

Pemakaian:
  python3 extract-tokens.py ../practice-site/styles.css ../tokens/
"""

import json
import re
import sys
from pathlib import Path

HEX_COLOR = re.compile(r"#[0-9a-fA-F]{3,8}\b")
RGB_COLOR = re.compile(r"rgba?\([^)]+\)")
VAR_DEF = re.compile(r"--([\w-]+)\s*:\s*([^;]+);")
FONT_FAMILY = re.compile(r"font-family\s*:\s*([^;]+);")
SPACING = re.compile(r"(\d+(?:\.\d+)?)(px|rem|em)\b")
RADIUS = re.compile(r"border-radius\s*:\s*([^;]+);")
SHADOW = re.compile(r"box-shadow\s*:\s*([^;]+);")


def clean(value):
    return " ".join(value.strip().split())


def extract(css_text):
    tokens = {
        "color": {},
        "font": {},
        "spacing": {},
        "radius": {},
        "shadow": {},
    }
    variables = {}
    for name, value in VAR_DEF.findall(css_text):
        variables[name] = clean(value)
    for name, value in variables.items():
        if "shadow" in name:
            tokens["shadow"][name] = value
        elif HEX_COLOR.search(value) or RGB_COLOR.search(value):
            tokens["color"][name] = value
        elif "font" in name:
            tokens["font"][name] = value
        elif "space" in name or "gap" in name:
            tokens["spacing"][name] = value
        elif "radius" in name:
            tokens["radius"][name] = value
        else:
            tokens.setdefault("other", {})[name] = value
    colors = sorted(set(HEX_COLOR.findall(css_text)))
    tokens["color"]["_literal_hex_in_file"] = colors
    fonts = sorted(set(clean(f) for f in FONT_FAMILY.findall(css_text)))
    tokens["font"]["_font_stacks_in_file"] = fonts
    radii = sorted(set(clean(r) for r in RADIUS.findall(css_text)))
    tokens["radius"]["_radius_values_in_file"] = radii
    shadows = sorted(set(clean(s) for s in SHADOW.findall(css_text)))
    tokens["shadow"]["_shadow_values_in_file"] = shadows
    return tokens


def to_css(tokens):
    lines = [":root {"]
    for group in ("color", "font", "spacing", "radius", "shadow"):
        for name, value in tokens[group].items():
            if name.startswith("_"):
                continue
            lines.append(f"  --{name}: {value};")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main(argv):
    if len(argv) != 3:
        print("Pakai: extract-tokens.py <berkas.css> <folder-output>")
        return 2
    css_path = Path(argv[1])
    out_dir = Path(argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)
    tokens = extract(css_path.read_text(encoding="utf-8"))
    (out_dir / "tokens.json").write_text(
        json.dumps(tokens, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (out_dir / "tokens.css").write_text(to_css(tokens), encoding="utf-8")
    color_count = len([k for k in tokens["color"] if not k.startswith("_")])
    print(f"Warna: {color_count} token, literal hex: {len(tokens['color']['_literal_hex_in_file'])}")
    print(f"Font: {len(tokens['font'])} entri, spacing: {len(tokens['spacing'])} token")
    print(f"Radius: {len(tokens['radius'])} entri, shadow: {len(tokens['shadow'])} entri")
    print(f"Tertulis: {out_dir / 'tokens.json'} dan {out_dir / 'tokens.css'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

#!/usr/bin/env python3
"""Nhung frame.png, anh don vi va font vao itc21_thiepmoi/assets.js duoi dang base64.

Can thiet de nut "Tai thiep" chay duoc khi mo itc21_thiepmoi.html truc tiep (file://):
anh tai tu file:// lam "ban" canvas nen toBlob() bi chan, con data URI thi khong.

Chay lai moi khi thay frame.png / anh don vi / font:
    python3 scripts/build_itc21_assets.py
"""
import base64
import json
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "itc21_thiepmoi"

DEPTS = [
    "bld-cty",
    "phong-hop-tac-va-phat-trien-kinh-doanh",
    "phong-tai-chinh-ke-hoach",
    "phong-to-chuc-hanh-chinh",
    "trung-tam-cong-nghe-va-du-lieu-so",
    "trung-tam-game-studio-1",
    "trung-tam-game-studio-2",
    "trung-tam-ky-thuat-dieu-hanh",
    "trung-tam-san-xuat-game",
    "trung-tam-vtc-audition",
    "van-phong-hcm",
]


def data_uri(name: str, mime: str) -> str:
    return f"data:{mime};base64," + base64.b64encode((DIR / name).read_bytes()).decode()


assets = {
    "frame": data_uri("frame.png", "image/png"),
    "font": data_uri("UTM Alexander.ttf", "font/ttf"),
    "depts": {d: data_uri(f"{d}.png", "image/png") for d in DEPTS},
}

out = DIR / "assets.js"
out.write_text(
    "// File tu sinh boi scripts/build_itc21_assets.py - khong sua tay.\n"
    f"window.ITC21_ASSETS = {json.dumps(assets)};\n"
)
print(f"wrote {out} ({out.stat().st_size // 1024} KB)")

"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)
    return [round(x1 * img_w / 1000), round(y1 * img_h / 1000), round(x2 * img_w / 1000), round(y2 * img_h / 1000)]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as im:
        img = ImageOps.exif_transpose(im).convert("RGB")
    w, h = img.size
    width = max(3, min(w, h) // 200)
    try:
        font = ImageFont.load_default(size=max(14, min(w, h) // 30))
    except TypeError:  # Pillow < 10.1 không nhận size
        font = ImageFont.load_default()
    draw = ImageDraw.Draw(img)
    if caption:  # vẽ trước để box/nhãn đè lên, không bị che
        tb = draw.textbbox((0, 0), caption, font=font)
        draw.rectangle([0, 0, tb[2] - tb[0] + 12, tb[3] - tb[1] + 12], fill=(0, 0, 0))
        draw.text((6 - tb[0], 6 - tb[1]), caption, fill=(255, 255, 255), font=font)
    for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED")):
        if not box:  # None hoặc [] (abstain)
            continue
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)
        tb = draw.textbbox((0, 0), label, font=font)
        ty = y1 - (tb[3] - tb[1]) - 2 * width
        if ty < 0:  # nhãn tràn mép trên -> đặt vào trong box
            ty = y1 + width
        draw.rectangle([x1, ty, x1 + tb[2] - tb[0] + 2 * width, ty + tb[3] - tb[1] + 2 * width], fill=color)
        draw.text((x1 + width - tb[0], ty + width - tb[1]), label, fill=(255, 255, 255), font=font)
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, "PNG")
    return out_path

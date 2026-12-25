#!/usr/bin/env python3
"""
Photo Calendar Wallpaper
------------------------------------
Place one landscape photo per month in ./photos using these filenames:
  01.jpg, 02.jpg, ... 12.jpg
Then run:
  pip install -r requirements.txt
  python photo-calendar.py
Optional:
  python photo-calendar.py --photos ./photos --out ./calendars --position bottom-left --size 1920x1080
"""
from __future__ import annotations

import argparse
import calendar
from lunar_python import Solar
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

MONTHS = [
    "JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE",
    "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"
]
WEEKDAYS = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]

LUNAR_MONTHS = {
    1: "正月", 2: "二月", 3: "三月",
    4: "四月", 5: "五月", 6: "六月",
    7: "七月", 8: "八月", 9: "九月",
    10: "十月", 11: "冬月", 12: "腊月",
}
LUNAR_DAYS = [
    "", "初一", "初二", "初三", "初四",
    "初五", "初六", "初七", "初八", "初九",
    "初十", "十一", "十二", "十三", "十四",
    "十五", "十六", "十七", "十八", "十九",
    "二十", "廿一", "廿二", "廿三", "廿四",
    "廿五", "廿六", "廿七", "廿八", "廿九",
    "三十",
]

FONT_DIR = Path(__file__).parent / "fonts"


def parse_size(value: str) -> tuple[int, int]:
    try:
        w, h = value.lower().split("x")
        return int(w), int(h)
    except Exception as exc:
        raise argparse.ArgumentTypeError("Size must look like 1920x1080") from exc

def parse_position(value: str) -> tuple[bool, bool]:
    try:
        t, l = value.lower().split("-")
        return t == "top", l == "left"
    except Exception as exc:
        raise argparse.ArgumentTypeError("Position must be '(top/bottom)-(left/right)'") from exc

def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    filename = "Arimo-Bold.ttf" if bold else "Arimo-Regular.ttf"
    return ImageFont.truetype(str(FONT_DIR / filename), size=size)

def load_chinese_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    return ImageFont.truetype(str(FONT_DIR / "NotoSansSC-Regular.ttf"), size=size)

def crop_cover(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    target_w, target_h = size
    ratio = max(target_w / image.width, target_h / image.height)
    new_size = (round(image.width * ratio), round(image.height * ratio))
    image = image.resize(new_size, Image.Resampling.LANCZOS)
    left = (image.width - target_w) // 2
    top = (image.height - target_h) // 2
    return image.crop((left, top, left + target_w, top + target_h))

def lunar_label(year: int, month: int, day: int) -> str:
    lunar = Solar.fromYmd(year, month, day).getLunar()
    if lunar.getJieQi() != "":
        return lunar.getJieQi()
    if lunar.getDay() == 1:
        month = lunar.getMonth()
        if month < 0:
            return "闰" + LUNAR_MONTHS[-month]
        return LUNAR_MONTHS[month]
    return LUNAR_DAYS[lunar.getDay()]

def make_calendar(year: int, month: int, size: tuple[int, int],
                  position: tuple[bool, bool], photo_path: Path) -> Image.Image:
    w, h = size
    photo = Image.open(photo_path).convert("RGB")
    canvas = crop_cover(photo, size)

    first_weekday, days_in_month = calendar.monthrange(year, month)
    # Python Monday=0; convert to Sunday=0 for the visual grid.
    start_col = (first_weekday + 1) % 7
    rows = (start_col + days_in_month + 6) // 7

    # A restrained photographic finish; retain the original image character.
    # Add a subtle dark veil only behind the calendar, not over the whole photo.
    scale = w / 1920
    margin = int(66 * scale)
    panel_w = int(420 * scale)
    # Dynamically size the panel height based on the number of rows needed for the month.
    panel_h = int((180 + rows * 48) * scale)
    x = margin if position[1] else w - panel_w - margin
    y = margin if position[0] else h - panel_h - margin

    overlay = Image.new("RGBA", size, (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    radius = int(20 * scale)
    od.rounded_rectangle(
        (x, y, x + panel_w, y + panel_h),
        radius=radius, fill=(10, 15, 20, 130),
        outline=(255, 255, 255, 48), width=max(1, int(1.2 * scale))
    )
    canvas = Image.alpha_composite(canvas.convert("RGBA"), overlay)
    draw = ImageDraw.Draw(canvas)

    title_font = load_font(int(39 * scale), True)
    year_font = load_font(int(18 * scale), False)
    weekday_font = load_font(int(15 * scale), True)
    day_font = load_font(int(24 * scale), False)
    lunar_font = load_chinese_font(int(12 * scale))

    pad_x = int(28 * scale)
    title_y = y + int(25 * scale)
    draw.text((x + pad_x, title_y), MONTHS[month - 1], font=title_font,
              fill=(255, 255, 255, 255), stroke_width=0)
    draw.text((x + pad_x, title_y + int(48 * scale)), str(year),
              font=year_font, fill=(225, 231, 235, 235))

    grid_top = title_y + int(98 * scale)
    cell_w = (panel_w - 2 * pad_x) / 7
    # Weekday labels
    for col, label in enumerate(WEEKDAYS):
        tx = x + pad_x + col * cell_w + cell_w / 2
        box = draw.textbbox((0, 0), label, font=weekday_font)
        draw.text((tx - (box[2] - box[0]) / 2, grid_top),
                  label, font=weekday_font, fill=(200, 211, 219, 235))

    day_top = grid_top + int(39 * scale)
    row_h = int(48 * scale)

    for day in range(1, days_in_month + 1):
        index = start_col + day - 1
        row, col = divmod(index, 7)
        cx = x + pad_x + col * cell_w + cell_w / 2
        cy = day_top + row * row_h
        label = str(day)
        box = draw.textbbox((0, 0), label, font=day_font)
        tw, th = box[2] - box[0], box[3] - box[1]
        # Sundays and Saturdays subtly warmer; other dates remain clean white.
        fill = (255, 211, 184, 255) if col in (0, 6) else (255, 255, 255, 248)
        draw.text((cx - tw / 2, cy), label, font=day_font, fill=fill)

        # Draw lunar date below Gregorian date
        lunar_text = lunar_label(year, month, day)
        lunar_box = draw.textbbox((0, 0), lunar_text, font=lunar_font)
        lunar_w = lunar_box[2] - lunar_box[0]
        draw.text((cx - lunar_w / 2, cy + int(22 * scale)), lunar_text, font=lunar_font, fill=fill)

    return canvas.convert("RGB")

def main() -> None:
    parser = argparse.ArgumentParser(description="Generate 12 photo calendar wallpapers.")
    parser.add_argument("--photos", type=Path, default=Path("photos"))
    parser.add_argument("--out", type=Path, default=Path("calendars"))
    parser.add_argument("--position", type=parse_position, default="bottom-left")
    parser.add_argument("--size", type=parse_size, default=(1920, 1080))
    parser.add_argument("--year", type=int, default=2027)
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    made = []
    for month in range(1, 13):
        photo = next((args.photos / f"{month:02d}{ext}" for ext in
                      (".jpg", ".jpeg", ".png", ".webp")
                      if (args.photos / f"{month:02d}{ext}").exists()), None)
        if photo is None:
            raise SystemExit(f"Missing photo for month {month}: expected {month:02d}.jpg (or .png/.webp)")
        result = make_calendar(args.year, month, args.size, args.position, photo)
        out_file = args.out / f"{args.year}-{month:02d}-{MONTHS[month-1].title()}.png"
        result.save(out_file, "PNG", optimize=True)
        made.append(out_file)
        print(f"Created {out_file}")

if __name__ == "__main__":
    main()

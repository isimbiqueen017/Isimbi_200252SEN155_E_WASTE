# Name: Isimbi queen
# Student ID: 20252SEN155
# Group: I Monday evening
# Project: E-WasteTrace Rwanda

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = Path(__file__).resolve().parent / "data_pipeline.png"
WIDTH, HEIGHT = 1800, 1120
COLORS = {
    "background": "#F4F7FB",
    "ink": "#14263D",
    "muted": "#53657A",
    "blue": ("#E5F0FF", "#4D79B8"),
    "green": ("#E4F4EC", "#448B68"),
    "gold": ("#FFF3D6", "#B2862D"),
    "purple": ("#F0E9F7", "#8664A5"),
    "red": ("#FCE8E6", "#B35A55"),
}
STAGES = [
    ("1  DATA SOURCE", "Phase 0 / IV", "Synthetic CSV · 500 records", "Reuse terms need confirmation", "blue"),
    ("2  QUALITY & DESIGN", "Phase II / IV", "34 raw fields · checks · staging", "UNF → 3NF · ERD/data dictionary", "green"),
    ("3  ORACLE DATABASE", "Phase III", "Oracle 19c project PDB", "ISIMBI_ADMIN · 10 business tables", "green"),
    ("4  CLEAN & LOAD", "Phase IV", "EWASTE_STAGING_RAW → cleaning", "Validated rows → normalized tables", "gold"),
    ("5  BUSINESS LOGIC", "Phase V", "Packages, procedures and functions", "Bulk cursor work · analytics", "purple"),
    ("6  RULES & AUDIT", "Phase VI", "Weekday/holiday DML triggers", "Least privilege · durable audit log", "red"),
    ("7  INNOVATION", "Phase VII", "Streamlit security monitor", "Read-only, bind-variable Oracle queries", "green"),
    ("8  FINAL RESULTS", "Phase VII", "Traceable e-waste lifecycle", "Operational analytics · audit decisions", "blue"),
]


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    filename = "arialbd.ttf" if bold else "arial.ttf"
    font_path = Path("C:/Windows/Fonts") / filename
    try:
        return ImageFont.truetype(str(font_path), size)
    except OSError:
        return ImageFont.load_default()


def draw_arrow(draw: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int]) -> None:
    draw.line((start, end), fill=COLORS["muted"], width=5)
    x1, y1 = start
    x2, y2 = end
    if x2 > x1:
        points = [(x2, y2), (x2 - 16, y2 - 10), (x2 - 16, y2 + 10)]
    elif y2 > y1:
        points = [(x2, y2), (x2 - 10, y2 - 16), (x2 + 10, y2 - 16)]
    else:
        points = [(x2, y2), (x2 + 16, y2 - 10), (x2 + 16, y2 + 10)]
    draw.polygon(points, fill=COLORS["muted"])


def main() -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), COLORS["background"])
    draw = ImageDraw.Draw(image)
    title_font = load_font(46, bold=True)
    card_title_font = load_font(24, bold=True)
    body_font = load_font(21)
    small_font = load_font(18)
    draw.text((70, 42), "E-WasteTrace Rwanda · Data Pipeline", font=title_font, fill=COLORS["ink"])
    draw.text(
        (72, 105),
        "From synthetic source records to governed, auditable operational decisions",
        font=body_font,
        fill=COLORS["muted"],
    )

    card_width, card_height = 375, 220
    x_positions = [60, 500, 940, 1380]
    y_positions = [215, 615]

    for index, stage in enumerate(STAGES):
        row, col = divmod(index, 4)
        x, y = x_positions[col], y_positions[row]
        heading, phase, line_one, line_two, color = stage
        fill, outline = COLORS[color]
        draw.rounded_rectangle(
            (x, y, x + card_width, y + card_height),
            radius=22,
            fill=fill,
            outline=outline,
            width=4,
        )
        draw.text((x + 24, y + 22), heading, font=card_title_font, fill=COLORS["ink"])
        draw.text((x + 24, y + 67), phase, font=small_font, fill=outline)
        draw.line((x + 24, y + 102, x + card_width - 24, y + 102), fill=outline, width=2)
        draw.text((x + 24, y + 123), line_one, font=body_font, fill=COLORS["ink"])
        draw.text((x + 24, y + 161), line_two, font=small_font, fill=COLORS["muted"])

    center_y_top = y_positions[0] + card_height // 2
    for col in range(3):
        draw_arrow(
            draw,
            (x_positions[col] + card_width + 10, center_y_top),
            (x_positions[col + 1] - 12, center_y_top),
        )
    draw_arrow(
        draw,
        (x_positions[3] + card_width // 2, y_positions[0] + card_height + 12),
        (x_positions[3] + card_width // 2, y_positions[1] - 16),
    )
    center_y_bottom = y_positions[1] + card_height // 2
    for col in range(3, 0, -1):
        draw_arrow(
            draw,
            (x_positions[col] - 12, center_y_bottom),
            (x_positions[col - 1] + card_width + 10, center_y_bottom),
        )

    note = (
        "Evidence note: Phase 0–II research and the original Phase I swimlane were not supplied. "
        "The dataset is labelled synthetic; confirm reuse terms before public release."
    )
    draw.rounded_rectangle((70, 930, WIDTH - 70, 1030), radius=16, fill="#FFF3D6", outline="#B2862D", width=3)
    draw.text((94, 962), note, font=small_font, fill=COLORS["ink"])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUTPUT, format="PNG", optimize=True)
    print(f"Generated {OUTPUT}")


if __name__ == "__main__":
    main()

"""Generate app icon PNG and Windows .ico for PyInstaller."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
ASSETS.mkdir(parents=True, exist_ok=True)


def draw_icon(size: int) -> Image.Image:
    img = Image.new("RGBA", (size, size), (11, 18, 32, 255))
    draw = ImageDraw.Draw(img)
    margin = size // 8
    draw.rounded_rectangle(
        (margin, margin, size - margin, size - margin),
        radius=size // 6,
        fill=(26, 35, 50, 255),
        outline=(56, 189, 248, 255),
        width=max(2, size // 64),
    )
    # Clock ring
    cx, cy = size // 2, size // 2
    r = size // 3
    draw.ellipse(
        (cx - r, cy - r, cx + r, cy + r),
        outline=(14, 165, 233, 255),
        width=max(3, size // 32),
    )
    # Hands
    draw.line((cx, cy, cx, cy - r // 2), fill=(248, 250, 252, 255), width=max(2, size // 48))
    draw.line((cx, cy, cx + r // 2, cy), fill=(251, 113, 133, 255), width=max(2, size // 48))
    try:
        font = ImageFont.truetype("segoeui.ttf", max(10, size // 10))
    except OSError:
        font = ImageFont.load_default()
    draw.text((cx, size - margin - size // 8), "PB2", anchor="mm", fill=(56, 189, 248, 255), font=font)
    return img


def main() -> None:
    base = draw_icon(256)
    base.save(ASSETS / "app_icon.png")
    base.save(
        ASSETS / "app_icon.ico",
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
    )
    print(f"Wrote {ASSETS / 'app_icon.png'} and {ASSETS / 'app_icon.ico'}")


if __name__ == "__main__":
    main()
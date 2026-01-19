import os
from PIL import Image, ImageDraw, ImageFont


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
FONT_DIR = os.path.join(ASSETS_DIR, "fonts")
BG_DIR = os.path.join(ASSETS_DIR, "backgrounds")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)

#image size
ASPECT_RATIOS = {
    "9:16": (1080, 1920),
    "1:1": (1080, 1080),
    "16:9": (1920, 1080)
}


PAGE_BG = "#0F172A"
TEXT_PRIMARY = "#F8FAFC"
TEXT_SECONDARY = "#CBD5E1"
ACCENT = "#38BDF8"
FEATURE_BG = "#1E293B"
CTA_BG = "#38BDF8"
CTA_TEXT = "#020617"


def draw_wrapped_left(draw, text, x, y, font, fill, max_width, gap=8):
    words = text.split()
    line = ""
    for w in words:
        test = line + (" " if line else "") + w
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            line = test
        else:
            draw.text((x, y), line, font=font, fill=fill)
            y += font.size + gap
            line = w
    draw.text((x, y), line, font=font, fill=fill)
    return y + font.size + gap


def draw_feature_flow(draw, features, x, y, font, max_width):
    cx, cy = x, y
    h = font.size + 18

    for f in features:
        tw = draw.textbbox((0, 0), f, font=font)[2]
        bw = tw + 32

        if cx + bw > x + max_width:
            cx = x
            cy += h + 14

        draw.rounded_rectangle(
            [cx, cy, cx + bw, cy + h],
            radius=h // 2,
            fill=FEATURE_BG,
            outline=ACCENT,
            width=2
        )

        draw.text(
            (cx + 16, cy + (h - font.size) // 2),
            f,
            font=font,
            fill=ACCENT
        )

        cx += bw + 14

    return cy + h + 26


def generate_modern(
    headline: str,
    property_type: str,
    location: str,
    features: list,
    price: str,
    phone: str,
    aspect_ratio: str = "9:16",
    image_path: str | None = None,
    output_name: str = "modern_flyer.png"
):
    WIDTH, HEIGHT = ASPECT_RATIOS.get(aspect_ratio, (1080, 1920))
    portrait = HEIGHT >= WIDTH

    canvas = Image.new("RGB", (WIDTH, HEIGHT), PAGE_BG)
    draw = ImageDraw.Draw(canvas)

   
    if image_path and os.path.exists(image_path):
        img = Image.open(image_path).convert("RGB")
    else:
        img = Image.open(os.path.join(BG_DIR, "modern.jpg")).convert("RGB")

    if portrait:
        IMG_H = int(HEIGHT * 0.42)
        img = img.resize((WIDTH, IMG_H), Image.LANCZOS)
        canvas.paste(img, (0, 0))
        content_x = 60
        content_y = IMG_H + 60
        content_w = WIDTH - 120
    else:
        IMG_W = int(WIDTH * 0.48)
        img = img.resize((IMG_W, HEIGHT), Image.LANCZOS)
        canvas.paste(img, (0, 0))
        content_x = IMG_W + 60
        content_y = 80
        content_w = WIDTH - IMG_W - 120

    overlay = Image.new("RGBA", img.size, (2, 6, 23, 120))
    canvas.paste(overlay, (0, 0), overlay)

    
    draw.polygon(
        [
            (content_x - 40, content_y - 20),
            (content_x + 220, content_y - 80),
            (content_x + 260, content_y + 20),
        ],
        fill="#1E293B"
    )

    for i in range(5):
        draw.ellipse(
            [
                content_x + i * 24,
                content_y - 110,
                content_x + i * 24 + 8,
                content_y - 102,
            ],
            fill=ACCENT
        )

    logo_path = os.path.join(ASSETS_DIR, "logos/logo.PNG")
    if os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")
        lw = int(WIDTH * 0.1)
        logo = logo.resize((lw, int(lw * logo.height / logo.width)))
        canvas.paste(logo, (40, 40), logo)

    headline_font = ImageFont.truetype(os.path.join(FONT_DIR, "Montserrat-Bold.ttf"), int(WIDTH * 0.05))
    meta_font = ImageFont.truetype(os.path.join(FONT_DIR, "Inter-Medium.ttf"), int(WIDTH * 0.028))
    body_font = ImageFont.truetype(os.path.join(FONT_DIR, "Inter-Regular.ttf"), int(WIDTH * 0.028))
    price_font = ImageFont.truetype(os.path.join(FONT_DIR, "Montserrat-SemiBold.ttf"), int(WIDTH * 0.042))
    cta_font = ImageFont.truetype(os.path.join(FONT_DIR, "Inter-Medium.ttf"), int(WIDTH * 0.030))

    #content
    y = content_y

    draw.text((content_x, y), property_type.upper(), font=meta_font, fill=ACCENT)
    y += meta_font.size + 6

    y = draw_wrapped_left(draw, location, content_x, y, meta_font, TEXT_SECONDARY, content_w)
    y = draw_wrapped_left(draw, headline, content_x, y + 8, headline_font, TEXT_PRIMARY, content_w)

    draw.rectangle([content_x, y + 6, content_x + 100, y + 10], fill=ACCENT)
    y += 28

    y = draw_feature_flow(draw, features, content_x, y, body_font, content_w)

    draw.text((content_x, y), "Starting at", font=meta_font, fill=TEXT_SECONDARY)
    y += meta_font.size + 6

    draw.text((content_x, y), price, font=price_font, fill=TEXT_PRIMARY)

    #cta 
    FOOTER_HEIGHT = int(HEIGHT * 0.10)
    footer_y = HEIGHT - FOOTER_HEIGHT

    draw.rectangle([0, footer_y, WIDTH, HEIGHT], fill=CTA_BG)

    cta_text = f"Call Now: {phone}"
    text_w = draw.textbbox((0, 0), cta_text, font=cta_font)[2]

    draw.text(
        ((WIDTH - text_w) // 2,
         footer_y + (FOOTER_HEIGHT - cta_font.size) // 2),
        cta_text,
        font=cta_font,
        fill=CTA_TEXT
    )

    
    out = os.path.join(OUTPUT_DIR, output_name)
    canvas.save(out)
    return out

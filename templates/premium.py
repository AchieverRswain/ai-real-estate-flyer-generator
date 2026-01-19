import os
from PIL import Image, ImageDraw, ImageFont


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
FONT_DIR = os.path.join(ASSETS_DIR, "fonts")
BG_DIR = os.path.join(ASSETS_DIR, "backgrounds")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_DIR, exist_ok=True)


ASPECT_RATIOS = {
    "9:16": (1080, 1920),
    "1:1": (1080, 1080),
    "16:9": (1920, 1080)
}

TEXT_PRIMARY = "#FFFFFF"
TEXT_SECONDARY = "#D1D5DB"
ACCENT_GOLD = "#C9A24D"
CARD_BG = "#0B0B0B"
BORDER_GOLD = "#C9A24D"
CTA_BG = "#000000"

def draw_wrapped_centered(draw, text, cx, y, font, fill, max_width, gap=10):
    words = text.split()
    lines, line = [], ""

    for w in words:
        test = line + (" " if line else "") + w
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            line = test
        else:
            lines.append(line)
            line = w
    lines.append(line)

    for l in lines:
        w = draw.textbbox((0, 0), l, font=font)[2]
        draw.text((cx - w // 2, y), l, font=font, fill=fill)
        y += font.size + gap

    return y


def draw_centered_in_box(draw, box, text, font, fill):
    x1, y1, x2, y2 = box
    w = draw.textbbox((0, 0), text, font=font)[2]
    h = draw.textbbox((0, 0), text, font=font)[3]
    draw.text(
        (x1 + (x2 - x1 - w) // 2, y1 + (y2 - y1 - h) // 2),
        text,
        font=font,
        fill=fill
    )

#premium template
def generate_premium(
    headline: str,
    property_type: str,
    location: str,
    features: list,
    price: str,
    phone: str,
    aspect_ratio: str = "9:16",
    image_path: str | None = None,
    output_name: str = "premium_flyer.png"
):
    WIDTH, HEIGHT = ASPECT_RATIOS.get(aspect_ratio, (1080, 1920))
    layout = "portrait" if HEIGHT >= WIDTH else "landscape"

    canvas = Image.new("RGB", (WIDTH, HEIGHT), "black")
    draw = ImageDraw.Draw(canvas)

    #background image
    if image_path and os.path.exists(image_path):
        bg = Image.open(image_path).convert("RGB")
    else:
        bg = Image.open(os.path.join(BG_DIR, "modern.jpg")).convert("RGB")

    if layout == "portrait":
        IMAGE_HEIGHT = int(HEIGHT * 0.55)
        bg = bg.resize((WIDTH, IMAGE_HEIGHT), Image.LANCZOS)
        canvas.paste(bg, (0, 0))
    else:
        IMAGE_WIDTH = int(WIDTH * 0.5)
        bg = bg.resize((IMAGE_WIDTH, HEIGHT), Image.LANCZOS)
        canvas.paste(bg, (0, 0))

    #logo
    logo_path = os.path.join(ASSETS_DIR, "logos/logo.PNG")
    if os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")
        lw = int(WIDTH * 0.12)
        logo = logo.resize((lw, int(lw * logo.height / logo.width)))
        canvas.paste(logo, (40, 40), logo)

    #content card
    if layout == "portrait":
        card_x = 60
        card_y = int(HEIGHT * 0.50)
        card_w = WIDTH - 120
        card_h = HEIGHT - card_y - 200
    else:
        card_x = int(WIDTH * 0.55)
        card_y = 80
        card_w = WIDTH - card_x - 80
        card_h = HEIGHT - 260

    draw.rounded_rectangle(
        [card_x, card_y, card_x + card_w, card_y + card_h],
        radius=32,
        fill=CARD_BG,
        outline=BORDER_GOLD,
        width=3
    )

    #fnts
    headline_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "PlayfairDisplay-Bold.ttf"),
        int(WIDTH * 0.045)
    )
    meta_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "Inter-Medium.ttf"),
        int(WIDTH * 0.028)
    )
    body_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "Inter-Regular.ttf"),
        int(WIDTH * 0.028)
    )
    price_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "PlayfairDisplay-Bold.ttf"),
        int(WIDTH * 0.042)
    )
    cta_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "Inter-Medium.ttf"),
        int(WIDTH * 0.032)
    )

    cx = card_x + card_w // 2
    y = card_y + 48
    max_w = card_w - 80

    y = draw_wrapped_centered(
        draw,
        f"{property_type} • {location}",
        cx, y,
        meta_font, TEXT_SECONDARY, max_w
    )

    y = draw_wrapped_centered(
        draw,
        headline,
        cx, y + 10,
        headline_font, TEXT_PRIMARY, max_w
    )

   #features list
    for f in features:
        y = draw_wrapped_centered(
            draw,
            f.upper(),
            cx, y + 6,
            body_font, TEXT_SECONDARY, max_w
        )

    y = draw_wrapped_centered(
        draw,
        price,
        cx, y + 20,
        price_font, ACCENT_GOLD, max_w
    )

    #call to action phone number
    footer_h = 140
    footer_y = HEIGHT - footer_h

    draw.rectangle([0, footer_y, WIDTH, HEIGHT], fill=CTA_BG)

    draw_wrapped_centered(
        draw,
        f"CALL NOW: {phone}",
        WIDTH // 2,
        footer_y + (footer_h - cta_font.size) // 2,
        cta_font,
        ACCENT_GOLD,
        WIDTH
    )

   
    output_path = os.path.join(OUTPUT_DIR, output_name)
    canvas.save(output_path)
    return output_path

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

BG_COLOR = "#FAFAFA"
TEXT_PRIMARY = "#1F2933"
TEXT_SECONDARY = "#4B5563"
ACCENT_GOLD = "#C9A24D"
CTA_BG = "#1F2933"


def draw_wrapped_centered(draw, text, center_x, y, font, fill, max_width, line_gap=10):
    words = text.split()
    lines, line = [], ""

    for w in words:
        test = line + (" " if line else "") + w
        if draw.textbbox((0, 0), test, font=font)[2] <= max_width:
            line = test
        else:
            lines.append(line)
            line = w

    if line:
        lines.append(line)

    for l in lines:
        w = draw.textbbox((0, 0), l, font=font)[2]
        draw.text((center_x - w // 2, y), l, fill=fill, font=font)
        y += font.size + line_gap

    return y

#classic
def generate_classic(
    headline: str,
    property_type: str,
    location: str,
    features: list,
    price: str,
    phone: str,
    aspect_ratio: str = "9:16",
    image_path: str | None = None,
    output_name: str = "classic.png"
):
    WIDTH, HEIGHT = ASPECT_RATIOS.get(aspect_ratio, (1080, 1920))
    layout = "portrait" if HEIGHT >= WIDTH else "landscape"

    canvas = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(canvas)

    if layout == "portrait":
        HERO_HEIGHT = int(HEIGHT * 0.45)
        CONTENT_START_Y = HERO_HEIGHT + 40
        FOOTER_HEIGHT = int(HEIGHT * 0.10)
    else:
        IMAGE_WIDTH = int(WIDTH * 0.45)
        CONTENT_START_X = IMAGE_WIDTH + 40
        CONTENT_WIDTH = WIDTH - IMAGE_WIDTH - 80
        FOOTER_HEIGHT = int(HEIGHT * 0.18)

    #main image
    if image_path and os.path.exists(image_path):
        bg = Image.open(image_path).convert("RGB")
    else:
        bg = Image.open(os.path.join(BG_DIR, "classic.webp")).convert("RGB")

    if layout == "portrait":
        bg = bg.resize((WIDTH, HERO_HEIGHT), Image.LANCZOS)
        canvas.paste(bg, (0, 0))
    else:
        bg = bg.resize((IMAGE_WIDTH, HEIGHT), Image.LANCZOS)
        canvas.paste(bg, (0, 0))

   #overlay design
    overlay = Image.new("RGBA", bg.size, (0, 0, 0, 70))
    canvas.paste(overlay, (0, 0), overlay)

    #logo
    logo_path = os.path.join(ASSETS_DIR, "logos/logo.PNG")
    if os.path.exists(logo_path):
        logo = Image.open(logo_path).convert("RGBA")
        lw = int(WIDTH * 0.12)
        logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
        canvas.paste(logo, (40, 40), logo)

    #fonts
    headline_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "PlayfairDisplay-Bold.ttf"),
        int(WIDTH * 0.055)
    )
    meta_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "Inter-Medium.ttf"),
        int(WIDTH * 0.030)
    )
    body_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "Inter-Regular.ttf"),
        int(WIDTH * 0.030)
    )
    price_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "PlayfairDisplay-Bold.ttf"),
        int(WIDTH * 0.045)
    )
    cta_font = ImageFont.truetype(
        os.path.join(FONT_DIR, "Inter-Medium.ttf"),
        int(WIDTH * 0.032)
    )

    #content
    if layout == "portrait":
        cx = WIDTH // 2
        y = CONTENT_START_Y
        max_w = int(WIDTH * 0.80)
    else:
        cx = CONTENT_START_X + CONTENT_WIDTH // 2
        y = 80
        max_w = CONTENT_WIDTH

    
    draw.rectangle([cx - 120, y, cx + 120, y + 3], fill=ACCENT_GOLD)
    y += 30

    # eadline
    y = draw_wrapped_centered(draw, headline, cx, y, headline_font, TEXT_PRIMARY, max_w)

    y += 10
    y = draw_wrapped_centered(
        draw,
        f"{property_type} • {location}",
        cx,
        y,
        meta_font,
        TEXT_SECONDARY,
        max_w
    )

    y += 20
    draw.rectangle([cx - 80, y, cx + 80, y + 2], fill=ACCENT_GOLD)
    y += 25

    # features
    for f in features:
        y = draw_wrapped_centered(draw, f"• {f}", cx, y, body_font, TEXT_PRIMARY, max_w)

    y += 25


    y = draw_wrapped_centered(draw, price, cx, y, price_font, ACCENT_GOLD, max_w)

    #cta 
    footer_y = HEIGHT - FOOTER_HEIGHT

    if layout == "portrait":
        draw.rectangle([0, footer_y, WIDTH, HEIGHT], fill=CTA_BG)
        draw_wrapped_centered(
            draw,
            f"Contact: {phone}",
            WIDTH // 2,
            footer_y + (FOOTER_HEIGHT - cta_font.size) // 2,
            cta_font,
            "white",
            WIDTH
        )
    else:
        draw.rectangle([CONTENT_START_X, footer_y, WIDTH, HEIGHT], fill=CTA_BG)
        draw_wrapped_centered(
            draw,
            f"Contact: {phone}",
            CONTENT_START_X + CONTENT_WIDTH // 2,
            footer_y + (FOOTER_HEIGHT - cta_font.size) // 2,
            cta_font,
            "white",
            CONTENT_WIDTH
        )

    output_path = os.path.join(OUTPUT_DIR, output_name)
    canvas.save(output_path)
    return output_path


#quik test
if __name__ == "__main__":
    generate_classic(
        headline="CLASSIC REAL ESTATE OFFERING",
        property_type="Villa",
        location="Juhu, Mumbai",
        features=[
            "4 BHK Spacious Layout",
            "Private Garden",
            "24x7 Security",
            "Dedicated Parking"
        ],
        price="₹4.5 Crores",
        phone="+91 98765 43210",
        aspect_ratio="9:16",
        output_name="classic_test.png"
    )

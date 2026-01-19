from PIL import Image, ImageDraw, ImageFont

img = Image.new("RGB", (1080, 400), "white")
draw = ImageDraw.Draw(img)

headline_font = ImageFont.truetype(
    "assets/fonts/Kanit-Black.ttf", 72
)

body_font = ImageFont.truetype(
    "assets/fonts/Poppins-Medium.ttf", 40
)

draw.text((540, 100), "Luxury 3 BHK Apartment",
          font=headline_font, fill="black", anchor="mm")

draw.text((540, 220), "Near Metro | Sea View",
          font=body_font, fill="gray", anchor="mm")

img.save("output/font_test.png")

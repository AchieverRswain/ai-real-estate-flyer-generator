import os
import base64
import requests
import uuid


STABILITY_API_KEY = os.getenv("STABILITY_API_KEY")

if not STABILITY_API_KEY:
    raise RuntimeError("❌ STABILITY_API_KEY not set in environment")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "output", "ai_images")
os.makedirs(OUTPUT_DIR, exist_ok=True)

STABILITY_URL = "https://api.stability.ai/v2beta/stable-image/generate/core"

#image size
ASPECT_IMAGE_SIZE = {
    "9:16": (1024, 1792),
    "1:1": (1024, 1024),
    "16:9": (1792, 1024),
}


# prompt template builder
def build_prompt(property_type: str, template_style: str) -> str:
    property_type = property_type.lower()
    template_style = template_style.lower()

    if template_style == "premium":
        vibe = (
            "ultra luxury interior, premium materials, marble flooring, "
            "gold accents, cinematic lighting"
        )
    elif template_style == "modern":
        vibe = (
            "modern minimalist interior, clean architecture, neutral tones, "
            "soft natural lighting"
        )
    else:  # classic
        vibe = (
            "classic elegant interior, warm lighting, timeless design, "
            "wood and stone textures"
        )

    return (
        f"{property_type} interior background, "
        f"{vibe}, "
        "wide angle view, architectural photography, photorealistic, "
        "high detail, no people, no text, no logos, background only"
    )


# for image generation 

def generate_ai_background(
    property_type: str,
    template_style: str,
    aspect_ratio: str = "9:16"
) -> str:
  

    width, height = ASPECT_IMAGE_SIZE.get(
        aspect_ratio, ASPECT_IMAGE_SIZE["9:16"]
    )

    prompt = build_prompt(property_type, template_style)

    headers = {
        "Authorization": f"Bearer {STABILITY_API_KEY}",
        "Accept": "application/json",
    }

    data = {
        "prompt": prompt,
        "width": width,
        "height": height,
        "output_format": "png",
    }

    response = requests.post(
        STABILITY_URL,
        headers=headers,
        files={"none": ("", "")},  
        data=data,
        timeout=90,
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"❌ Stability AI failed ({response.status_code}): {response.text}"
        )

    result = response.json()

    if "image" not in result:
        raise RuntimeError("❌ Invalid response from Stability AI")

    image_bytes = base64.b64decode(result["image"])

    filename = f"ai_{uuid.uuid4().hex[:10]}.png"
    image_path = os.path.join(OUTPUT_DIR, filename)

    with open(image_path, "wb") as f:
        f.write(image_bytes)

    return image_path


# only for test puropses

if __name__ == "__main__":
    path = generate_ai_background(
        property_type="Apartment",
        template_style="Modern",
        aspect_ratio="9:16"
    )
    print("✅ AI image generated at:", path)

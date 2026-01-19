from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import List
import os, uuid, shutil, zipfile

from templates.classic import generate_classic
from templates.modern import generate_modern
from templates.premium import generate_premium

from ai_image import generate_ai_background   


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

OUTPUT_DIR = os.path.join(BASE_DIR, "output")
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
WEB_DIR = os.path.join(BASE_DIR, "web")
STATIC_DIR = os.path.join(BASE_DIR, "static")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(UPLOAD_DIR, exist_ok=True)


app = FastAPI(title="Real Estate Flyer Generator")

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    with open(os.path.join(WEB_DIR, "index.html"), "r", encoding="utf-8") as f:
        return f.read()


@app.post("/generate-flyers")
def generate_flyers(
    headline: str = Form(...),
    property_type: str = Form(...),
    location: str = Form(...),
    features: str = Form(...),
    price: str = Form(...),
    phone: str = Form(...),
    aspect_ratio: str = Form("9:16"),

    templates: List[str] = Form(..., alias="templates[]"),

   #ai select option
    use_ai: bool = Form(False),
    use_ai_image: bool = Form(False),

    image: UploadFile = File(...)
):
    uid = str(uuid.uuid4())[:8]

    #saving uploaded image
    ext = os.path.splitext(image.filename)[-1].lower()
    upload_image_path = os.path.join(UPLOAD_DIR, f"{uid}{ext}")

    with open(upload_image_path, "wb") as f:
        shutil.copyfileobj(image.file, f)

    
    # img src logic ai/normal
  
    if use_ai_image:
        
        final_image_path = generate_ai_background(
            property_type=property_type,
            template_style=templates[0],   # first selected template
            aspect_ratio=aspect_ratio
        )
    else:
        final_image_path = upload_image_path

  
    features_list = [x.strip() for x in features.split(",") if x.strip()]
    templates = [t.lower() for t in templates]

   #text enhancement using ai 
    if use_ai:
        from ai_text import enhance_property_text

        ai_result = enhance_property_text(
            headline=headline,
            features=features_list,
            property_type=property_type,
            location=location
        )

        headline = ai_result["headline"]
        features_list = ai_result["features"]

    generated = {}
    zip_items = []

    #template generation
    if "classic" in templates:
        path = generate_classic(
            headline, property_type, location, features_list,
            price, phone, aspect_ratio,
            final_image_path,
            f"{uid}_classic.png"
        )
        generated["classic"] = f"/preview/{os.path.basename(path)}"
        zip_items.append((path, "classic.png"))

    if "modern" in templates:
        path = generate_modern(
            headline, property_type, location, features_list,
            price, phone, aspect_ratio,
            final_image_path,
            f"{uid}_modern.png"
        )
        generated["modern"] = f"/preview/{os.path.basename(path)}"
        zip_items.append((path, "modern.png"))

    if "premium" in templates:
        path = generate_premium(
            headline, property_type, location, features_list,
            price, phone, aspect_ratio,
            final_image_path,
            f"{uid}_premium.png"
        )
        generated["premium"] = f"/preview/{os.path.basename(path)}"
        zip_items.append((path, "premium.png"))

    # zip file output
    zip_path = os.path.join(OUTPUT_DIR, f"{uid}_flyers.zip")

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for path, name in zip_items:
            zipf.write(path, name)

    generated["zip"] = f"/download/{os.path.basename(zip_path)}"
    return generated

#img preview
@app.get("/preview/{filename}")
def preview(filename: str):
    return FileResponse(os.path.join(OUTPUT_DIR, filename))

#download function
@app.get("/download/{filename}")
def download(filename: str):
    return FileResponse(
        os.path.join(OUTPUT_DIR, filename),
        media_type="application/zip",
        filename="flyers.zip"
    )

-------- AI Real Estate Flyer Generator---------
Transform property data into professional marketing assets in seconds.

 How It Works: A Step-by-Step Walkthrough




1️⃣ The User Interface:
A minimalist, high-performance dashboard designed for ease of use, allowing agents to transform property data into marketing material instantly. <img width="1440" alt="UI Dashboard" src="https://github.com/user-attachments/assets/0ac610c2-2600-4cd8-af4c-7e4744211800" />

2️⃣ Intelligent Configuration:
Input property details and toggle AI Support. Choose Text Enhancement (powered by Groq) to polish descriptions or AI Image Generation (powered by Stability AI) for high-fidelity backgrounds. <img width="1440" alt="Inputs and AI Toggle" src="https://github.com/user-attachments/assets/20587e5b-75cd-4385-a0e7-cf0b818a5ac0" />

3️⃣ Image Selection & Fallbacks:
Upload your own property photos or let the system utilize a professionally curated default background. The AI ensures the image matches the selected architectural style. <img width="1440" alt="Image Selection" src="https://github.com/user-attachments/assets/fd8a3986-d508-4544-aeb4-c9519cd8c7d6" />




4️⃣ Instant Multi-Template Results:
In seconds, the engine renders three distinct professional styles: Classic, Modern, and Premium. View them in a real-time preview before downloading the high-resolution assets. <img width="1440" alt="Results Preview" src="https://github.com/user-attachments/assets/475e6508-613d-408f-a5c1-a5b8153c5689" />






<img width="1024" height="1024" alt="Gemini_Generated_Image_a35p43a35p43a35p" src="https://github.com/user-attachments/assets/7f63edea-c3ff-463c-b858-482e2bfe067f" />




## ✨ Key Features

### 🎨 Multi-Template Flyer Generation
Generate flyers in three professionally designed styles:
* **Classic** – Elegant, timeless real-estate design
* **Modern** – Clean, abstract, contemporary layouts
* **Premium** – Luxury, high-end marketing visuals

**Each template automatically adapts to:**
* **9:16** (Instagram / Reels)
* **1:1** (Posts)
* **16:9** (Banners / Ads)

---

### 🤖 AI-Powered Text Enhancement (Optional)
Enhance user-provided content using AI:
* **Refines headlines:** Makes them catchy and professional.
* **Polishes descriptions:** Improves grammar and flow.
* **Zero Hallucination:** Keeps original intent (AI enhances, doesn’t invent data).
* **Powered by:** LLMs via **Groq API**.

---

### 🖼️ AI Image Generation (Optional)
Generate photorealistic background images using **Stability AI**:
* **Interior-focused:** Tailored for real estate aesthetics.
* **Style-aware:** Matches your choice of Classic, Modern, or Premium.
* **Aspect-ratio aware:** Fits perfectly into your selected dimensions.
* **Safe for Marketing:** No text, no logos, just high-quality visuals.

---

### 📦 One-Click ZIP Download
* Generates multiple flyers at once.
* Automatically packages selected templates into a single ZIP file.
* Instant download for immediate use.

---

### 🌐 Full Web Application
* **Backend:** Built with **FastAPI** for high-performance routing.
* **Frontend:** Clean HTML5 + CSS3 + Vanilla JS.
* **Features:** Real-time preview links and multi-format image upload support.

---

## 🛠️ API Usage Instructions

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **GET** | `/` | Returns the main Web UI dashboard. |
| **POST** | `/generate-flyers` | Core endpoint for processing data and AI generation. |

---

## 🧠 Smart AI Features

#### **AI Text Enhancement**
* **Trigger:** Enabled when `use_ai = true`.
* **Scope:** Enhances Headline and Feature phrasing.
* **Constraint:** Does **NOT** invent features; it only rewrites user input for better conversion.

#### **AI Image Generation**
* **Service:** Uses **Stability AI**.
* **Logic:** Generates a full background image based on Property Type, Template Style, and Aspect Ratio.
* **Note:** If enabled, this will override the manually uploaded image.






# ⚔️ Cross: Generative Anime Fusion Engine

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![AI](https://img.shields.io/badge/LLM-Google%20Gemini-orange)
![AI](https://img.shields.io/badge/Image%20Gen-Stable%20Diffusion%20XL-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

**Cross** is an AI-powered application that generates unique anime characters by conceptually fusing different narrative and visual universes (e.g., _"Dragon Ball Z x Studio Ghibli"_).

It demonstrates an **Agentic Workflow** where a Large Language Model (LLM) acts as a "Prompt Engineer" to guide a Diffusion Model in generating precise visual assets.

---

## 🚀 Features

- **Multimodal Generation:** Converts text descriptions into rich character backstories and visual portraits.
- **Dynamic Prompt Engineering:** Uses **Google Gemini 1.5 Flash** to translate user intent into optimized technical prompts for Stable Diffusion.
- **Serverless Architecture:** Runs entirely on cloud inference APIs (Google AI Studio & Hugging Face), requiring **no local GPU**.
- **Robust Image Generation:** Powered by **Stable Diffusion XL Base 1.0** via the Hugging Face Inference API for high reliability and adherence to prompts.
- **Interactive UI:** Built with **Streamlit** for real-time interaction.

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit (Python)
- **Logic & Reasoning:** Google Gemini API (`google-generativeai`)
- **Image Generation:** Hugging Face Inference API (Serverless)
- **Model:** `stabilityai/stable-diffusion-xl-base-1.0`
- **Environment Management:** `python-dotenv`

---

## 📂 Project Structure

```text
Cross/
│
├── app.py               # Main Frontend application (Streamlit)
├── backend.py           # Logic layer: Handles API calls to Gemini and HF
├── requirements.txt     # Python dependencies
├── .env                 # API Keys (Not included in repo)
├── .gitignore           # Git ignore rules
├── check_models.py      # Utility script to debug Google Models
├── test_image.py        # Utility script to test Hugging Face connection
├── LICENSE              # MIT License
└── README.md            # Documentation
```

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone [https://github.com/YOUR_USERNAME/Cross.git](https://github.com/YOUR_USERNAME/Cross.git)
cd Cross
```

### 2. Create a Virtual Environment

It is recommended to use a virtual environment to manage dependencies.

```bash
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a file named .env in the root directory (do not commit this file). Add your API keys:

```Ini, TOML
# Get your key at: [https://aistudio.google.com/](https://aistudio.google.com/)
GOOGLE_API_KEY="AIzaSy..."

# Get your token at: [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
# IMPORTANT: Ensure the token has 'Inference' permissions enabled.
HF_TOKEN="hf_..."
```

## ▶️ Usage

Once installed and configured, run the application:

```bash
streamlit run app.py
```

1. Access the App: The app will open in your browser automatically at http://localhost:8501.

2. Enter a Description: e.g., "A cyberpunk samurai who hates technology."

3. Select a Crossover Style: e.g., "Naruto x Cyberpunk Edgerunners."

4. Click Generate: The AI will write a backstory and generate the character's image.

## 🧩 How it Works (Architecture)

1. User Input: The user provides a natural language description and selects a style.

2. LLM Processing (Gemini):

   -The backend sends the input to Google Gemini.

   -Gemini acts as a creative writer to generate a name and backstory.

   -Gemini acts as a Prompt Engineer to generate a highly technical string (e.g., "masterpiece, best quality, cel shaded, 1boy, katana...") tailored for the image model.

3. Image Synthesis (Stable Diffusion):

   -The technical prompt is sent to the Hugging Face Inference API (SDXL Base 1.0).

   -The API returns the raw image bytes.

4. Display: Streamlit renders the story and the image to the user.

## 🐛 Troubleshooting

1. Error: 403 / Permission Denied: Check your HF_TOKEN. It must be a Fine-grained token with "Make calls to Inference Providers" enabled in Hugging Face settings.

2. Error: 503 / Model Loading: The API is waking up the model (Cold Start). Wait 20 seconds and try again.

3. Connection Errors: Ensure you are not behind a strict firewall or VPN blocking Hugging Face/Google domains.

4. Debug: Run python test_image.py to isolate and test the image generation connection.

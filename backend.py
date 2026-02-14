import os
import time
import json
import requests
import google.generativeai as genai
from dotenv import load_dotenv

# 1. Cargar entorno
load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")

# 2. Configurar Gemini (Texto)
# Usamos el modelo 'gemini-1.5-flash' o 'gemini-pro'
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)

# 3. Configurar Hugging Face (Imagen)
# IMPORTANTE: Usamos la URL nueva (router) y el modelo estable (SDXL Base)
# Si quieres volver al modelo de Anime después, cambia solo el nombre al final de la URL
HF_API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
HF_HEADERS = {"Authorization": f"Bearer {HF_TOKEN}"}

def clean_json_text(text):
    """Limpia el texto de Gemini si devuelve bloques de código markdown"""
    text = text.replace("```json", "").replace("```", "").strip()
    return text

def generate_character_logic(user_desc, style_crossover):
    """Genera la historia y el prompt usando Gemini"""
    try:
        # Intentamos usar el modelo flash, si falla usamos pro
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = f"""
        Act as an expert Anime Creator.
        User Request: "{user_desc}"
        Style Crossover: "{style_crossover}"
        
        Output JSON format only:
        {{
            "name": "Character Name",
            "backstory": "Short story (max 40 words)",
            "image_prompt": "masterpiece, best quality, anime style, {style_crossover} style, character description..."
        }}
        """
        
        response = model.generate_content(prompt)
        cleaned_text = clean_json_text(response.text)
        return json.loads(cleaned_text)
        
    except Exception as e:
        print(f"❌ Error en Gemini: {e}")
        return None

def generate_image_api(prompt):
    """Genera la imagen usando Hugging Face (con la URL nueva)"""
    payload = {
        "inputs": prompt,
        "parameters": {
            "negative_prompt": "low quality, bad anatomy, ugly, deformed",
            "width": 1024,
            "height": 1024,
        }
    }
    
    print(f"📡 Enviando prompt a: {HF_API_URL}")
    
    try:
        response = requests.post(HF_API_URL, headers=HF_HEADERS, json=payload)
        
        # Depuración en terminal
        print(f"📥 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            return response.content
        else:
            print(f"⚠️ Error API Hugging Face: {response.text}")
            return None
            
    except Exception as e:
        print(f"❌ Error de Conexión en Image Gen: {e}")
        return None
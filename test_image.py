import os
import requests
from dotenv import load_dotenv

# 1. Cargar entorno
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

# --- CAMBIO IMPORTANTE: Usamos el modelo base de SDXL que es muy estable ---
# URL NUEVA (Router):
API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"

HEADERS = {"Authorization": f"Bearer {HF_TOKEN}"}

print("--- DIAGNÓSTICO DE IMAGEN ---")
print(f"Token leído: {HF_TOKEN[:5]}..." if HF_TOKEN else "❌ NO HAY TOKEN")
print(f"Usando URL: {API_URL}")

payload = {
    "inputs": "masterpiece, best quality, a cute cat in space, anime style",
}

try:
    response = requests.post(API_URL, headers=HEADERS, json=payload)
    
    print(f"Código de Respuesta: {response.status_code}")
    
    if response.status_code == 200:
        print("✅ ¡ÉXITO TOTAL! La imagen se generó correctamente.")
        print(f"Tamaño recibido: {len(response.content)} bytes")
    else:
        print("❌ FALLÓ:")
        print(response.text)

except Exception as e:
    print(f"❌ Error de conexión Python: {e}")
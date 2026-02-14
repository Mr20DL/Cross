import streamlit as st
from PIL import Image
from io import BytesIO
import backend

# Configuración de la página
st.set_page_config(page_title="Cross | Anime Generator", page_icon="⚔️")

# Título y Descripción
st.title("⚔️ Cross: Anime Character Fusion")
st.markdown("Genera personajes únicos mezclando universos de anime usando **IA Generativa**.")

# Sidebar para controles
with st.sidebar:
    st.header("⚙️ Configuración")
    input_desc = st.text_area("Descripción del Personaje", 
                              "Un guerrero cibernético que usa una katana láser")
    
    style_option = st.selectbox("Estilo Crossover (Fusión)", [
        "Dragon Ball Z x Studio Ghibli",
        "Naruto x Cyberpunk Edgerunners",
        "One Piece x Attack on Titan",
        "Demon Slayer x Disney",
        "JoJo's Bizarre Adventure x Pokemon",
        "Bleach x Vaporwave Aesthetics"
    ])
    
    generate_btn = st.button("✨ Generar Personaje", type="primary")

# Área principal
if generate_btn:
    if not input_desc:
        st.warning("¡Por favor escribe una descripción!")
    else:
        with st.status("🧠 Diseñando personaje con IA...", expanded=True) as status:
            st.write("Conectando con el motor narrativo...")
            char_data = backend.generate_character_logic(input_desc, style_option)
            
            if char_data:
                status.update(label="✅ Diseño completado!", state="complete", expanded=False)
                
                col1, col2 = st.columns([1, 1.5])
                
                with col1:
                    st.subheader(char_data["name"])
                    st.info(f"**Estilo:** {style_option}")
                    st.write(f"**Historia:** {char_data['backstory']}")
                    with st.expander("Ver Prompt Técnico"):
                        st.code(char_data["image_prompt"], language="bash")

                with col2:
                    st.write("🎨 Dibujando (esto puede tardar unos segundos)...")
                    image_bytes = backend.generate_image_api(char_data["image_prompt"])
                    
                    if image_bytes:
                        try:
                            image = Image.open(BytesIO(image_bytes))
                            st.image(image, caption=f"{char_data['name']} - {style_option}", use_container_width=True)
                            
                            buf = BytesIO()
                            image.save(buf, format="PNG")
                            st.download_button(label="Descargar Imagen", data=buf.getvalue(), file_name="character.png", mime="image/png")
                        except:
                            st.error("Error al procesar la imagen. La API de Hugging Face podría estar ocupada (Rate Limit). Intenta de nuevo.")
                    else:
                        st.error("Fallo al conectar con el servidor de imágenes.")
            else:
                st.error("Hubo un error generando la historia. Verifica tu API Key de Google.")
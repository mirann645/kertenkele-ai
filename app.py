import streamlit as st
import google.generativeai as genai

# --- 1. AYARLAR ---
st.set_page_config(page_title="Kertenkele AI", page_icon="🦎", layout="centered")
st.title("🦎 Kertenkele AI")
st.caption("Miran'ın Kişisel Asistanı")

# GÜVENLİK AYARI: Anahtarı kodun içinden değil, gizli kasadan alıyoruz
# Eğer bilgisayarında çalışıyorsan ve secrets dosyası yoksa hata vermesin diye try-except koyduk
try:
    if "GOOGLE_API_KEY" in st.secrets:
        api_key = st.secrets["GOOGLE_API_KEY"]
    else:
        # Bilgisayarında test ederken buraya eski usul anahtarını yazabilirsin
        # Ama GitHub'a yüklerken burayı boş bırak veya sil!
        api_key = "BURAYA_ANAHTARINI_YAZABİLİRSİN_AMA_GİTHUB_İÇİN_SİL"
    
    genai.configure(api_key=api_key)
except Exception as e:
    st.error("API Anahtarı bulunamadı!")

# --- 2. BEYİN (Otomatik Bağlantı) ---
@st.cache_resource
def load_brain():
    try:
        model_list = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        selected_model = next((m for m in model_list if 'flash' in m), model_list[0])
        return genai.GenerativeModel(selected_model)
    except:
        return genai.GenerativeModel('gemini-pro')

model = load_brain()

# --- 3. SOHBET ---
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Selam Miran! Ben Kertenkele. İnternete çıktık mı? 🦎"}]

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user", avatar="👤").write(msg["content"])
    else:
        st.chat_message("assistant", avatar="🦎").write(msg["content"])

if prompt := st.chat_input("Buraya yaz..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user", avatar="👤").write(prompt)

    with st.chat_message("assistant", avatar="🦎"):
        placeholder = st.empty()
        placeholder.markdown("Thinking...")
        try:
            full_prompt = f"Sen Kertenkele AI. Miran'ın asistanı. Kısa cevap ver. Soru: {prompt}"
            response = model.generate_content(full_prompt)
            placeholder.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            placeholder.error("Bir hata oluştu.")

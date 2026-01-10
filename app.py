import streamlit as st
import google.generativeai as genai
from PIL import Image
import base64

# Sayfa ayarları
st.set_page_config(page_title="Kertenkele AI", page_icon="🦎", layout="centered")

# API Anahtarını Buraya Yapıştır (Seninkini buraya ekle!)
GOOGLE_API_KEY = "BURAYA_KENDI_API_ANAHTARINI_YAZ"
genai.configure(api_key=GOOGLE_API_KEY)

# Modelleri tanımlayalım
text_model = genai.GenerativeModel('gemini-1.5-flash')

# Ses çalma fonksiyonu (HTML kullanarak)
def autoplay_audio(text):
    # Google'ın ücretsiz TTS servisini basitçe çağırıyoruz
    tts_url = f"https://translate.google.com/translate_tts?ie=UTF-8&tl=tr&client=tw-ob&q={text.replace(' ', '+')}"
    html_code = f'<iframe src="{tts_url}" allow="autoplay" style="display:none"></iframe>'
    st.components.v1.html(html_code)

st.title("🦎 Kertenkele AI v3.0 (Pro)")
st.markdown("---")

# Yan menü - Özellik Seçimi
option = st.sidebar.selectbox(
    'Bir Mod Seçin:',
    ('Sohbet & Görsel Analiz', 'Görsel Oluşturma', 'Ayarlar')
)

if option == 'Sohbet & Görsel Analiz':
    st.subheader("📸 Gözlemci ve Konuşmacı Modu")
    
    uploaded_file = st.file_uploader("Bir resim yükle...", type=['png', 'jpg', 'jpeg'])
    user_input = st.text_input("Mesajını yaz:")
    
    col1, col2 = st.columns(2)
    with col1:
        send_btn = st.button("Sadece Yazılı Cevap")
    with col2:
        voice_btn = st.button("Sesli Cevap Ver")

    if send_btn or voice_btn:
        if uploaded_file is not None:
            img = Image.open(uploaded_file)
            st.image(img, caption='Analiz Edilen Resim', use_container_width=True)
            response = text_model.generate_content([user_input if user_input else "Bu resimde ne görüyorsun?", img])
        elif user_input:
            response = text_model.generate_content(user_input)
        
        if 'response' in locals():
            cevap = response.text
            st.success(f"🦎 Kertenkele: {cevap}")
            
            if voice_btn:
                autoplay_audio(cevap[:200]) # Çok uzun metinlerde hata vermemesi için ilk 200 karakter

elif option == 'Görsel Oluşturma':
    st.subheader("🎨 Hayal Gücü Modu")
    prompt = st.text_input("Ne çizmemi istersin? (Detaylı yazarsan harika olur)")
    if st.button("Tasarla"):
        response = text_model.generate_content(f"Bana şu görseli çok detaylı betimle: {prompt}")
        st.write("🦎 Çizim Planım:", response.text)

st.markdown("---")
st.caption(f"Miran YAZAR | Cihaz: Samsung Galaxy A33 5G Destekli")

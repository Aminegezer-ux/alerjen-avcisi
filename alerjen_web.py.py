import streamlit as st

# Alerjen Veri Tabanı
ALLERGEN_INFO = {
    "Gluten 🌾": {"terms": ["gluten", "bugday", "arpa", "cavdar", "malt", "un", "nisasta"], "color": "#FF4B4B"},
    "Süt / Laktoz 🥛": {"terms": ["laktoz", "sut", "suttozu", "peynir", "whey", "kazein", "tereyag", "krema"], "color": "#1C83E1"},
    "Kuruyemiş 🥜": {"terms": ["fistik", "findik", "badem", "ceviz", "kaju", "antep"], "color": "#E06310"},
    "Soya 🫘": {"terms": ["soya", "lesitin"], "color": "#29B09D"},
    "Susam 🥯": {"terms": ["susam", "tahin"], "color": "#7D35B0"}
}

# Akıllı Uyarı Sistemi: Ürün isimleri kontrolü
GENEL_URUNLER = ["cips", "biskuvi", "cikolata", "kek", "gofret", "kraker", "makarna", "ekmek", "salam", "sosis"]

st.set_page_config(page_title="Alerjen Avcısı", page_icon="🛡️", layout="wide")

# GÖRSEL İYİLEŞTİRMELER (CSS)
st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF !important; }
    
    /* Başlıklar ve Yazılar */
    h1, h2, h3, p, span, label { color: #1A1C25 !important; font-family: 'Segoe UI', sans-serif; }
    
    /* Adım Kartları - Daha Belirgin ve Şık */
    .step-box {
        background-color: #FFFFFF;
        border: 1px solid #E6E9EF;
        padding: 30px;
        border-radius: 25px;
        text-align: center;
        box-shadow: 0 10px 20px rgba(0,0,0,0.05);
        transition: transform 0.3s;
    }
    .step-box:hover { transform: translateY(-5px); border-color: #FF4B4B; }
    .step-number { font-size: 60px !important; font-weight: 900; color: #FF4B4B !important; line-height: 1; }
    .step-title { font-size: 24px !important; font-weight: 800; color: #1A1C25 !important; margin: 10px 0; }
    
    /* Metin Alanı - Dev Puntolar */
    .stTextArea textarea { 
        font-size: 22px !important; 
        color: #000000 !important; 
        border-radius: 15px !important;
        border: 2px solid #E6E9EF !important;
        background-color: #F8F9FB !important;
    }

    /* Kırmızı Analiz Butonu */
    .stButton>button {
        background: linear-gradient(90deg, #FF4B4B 0%, #FF6B6B 100%) !important;
        color: white !important;
        font-weight: 800 !important;
        font-size: 28px !important;
        border-radius: 20px !important;
        height: 85px !important;
        border: none !important;
        box-shadow: 0 4px 15px rgba(255, 75, 75, 0.3) !important;
        margin-top: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# ÜST BAŞLIK VE GİRİŞ
st.markdown("<h1 style='text-align: center; font-size: 70px; margin-bottom: 10px;'>🛡️ ALERJEN AVCISI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 26px; color: #666 !important; margin-bottom: 60px;'>Hocanızın Rehberliğinde: En Güvenilir İçerik Analiz Sistemi</p>", unsafe_allow_html=True)

# 3 ADIMLI KULLANICI REHBERİ
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("<div class='step-box'><div class='step-number'>1</div><div class='step-title'>KOPYALA</div><p>Ürün arkasındaki 'İçindekiler' listesini kopyalayın.</p></div>", unsafe_allow_html=True)
with col2:
    st.markdown("<div class='step-box'><div class='step-number'>2</div><div class='step-title'>YAPIŞTIR</div><p>Aşağıdaki geniş alana metni aktarın.</p></div>", unsafe_allow_html=True)
with col3:
    st.markdown("<div class='step-box'><div class='step-number'>3</div><div class='step-title'>ANALİZ ET</div><p>Butona basın ve riskleri anında görün!</p></div>", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# ANA GİRİŞ ALANI
st.markdown("<h3 style='font-size: 32px; border-left: 8px solid #FF4B4B; padding-left: 15px;'>📋 İçindekiler Listesi</h3>", unsafe_allow_html=True)
input_text = st.text_area("", placeholder="Örnek: Buğday unu, nişasta, süt tozu, lesitin...", height=250, label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)

# ANALİZ VE MANTIK KISMI
if st.button("🚀 ŞİMDİ ANALİZİ BAŞLAT", use_container_width=True):
    # Metni temizleme
    metin_temiz = input_text.lower().strip()
    
    if not metin_temiz:
        st.error("❌ Hata: Lütfen analiz etmek için bir içerik listesi yapıştırın!")
    
    # --- SENİN İSTEDİĞİN KRİTİK DÜZELTME BURASI ---
    # Eğer metin çok kısaysa veya sadece genel bir ürün ismiyse uyar:
    elif metin_temiz in GENEL_URUNLER or len(metin_temiz.split()) < 3:
        st.markdown(f"""
            <div style="background-color: #FFF3CD; border-left: 10px solid #FFA000; padding: 30px; border-radius: 15px;">
                <h3 style="color: #856404 !important; margin: 0;">⚠️ EKSİK BİLGİ GİRİLDİ!</h3>
                <p style="font-size: 20px; color: #856404 !important; margin-top: 10px;">
                    Sadece <b>'{input_text}'</b> yazdınız. Sistem bu ürünün içeriğini bilemez. 
                    Lütfen doğru sonuç için paketin üzerindeki tam <b>İÇİNDEKİLER</b> listesini buraya yapıştırın.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    else:
        found_any = False
        st.markdown("<h2 style='border-bottom: 3px solid #FF4B4B; padding-bottom: 10px; margin-top: 30px;'>📊 Analiz Raporu</h2>", unsafe_allow_html=True)
        
        for allergen, data in ALLERGEN_INFO.items():
            matches = [t for t in data["terms"] if t in metin_temiz]
            
            if matches:
                found_any = True
                st.markdown(f"""
                    <div style="background-color: #FFF5F5; border-left: 12px solid {data['color']}; padding: 30px; border-radius: 20px; margin-bottom: 20px; box-shadow: 0 4px 6px rgba(0,0,0,0.05);">
                        <h2 style="color: {data['color']} !important; margin: 0; font-size: 32px;">⚠️ {allergen} TESPİT EDİLDİ!</h2>
                        <p style="font-size: 22px; color: #333 !important; margin-top: 15px;">Risk oluşturan içerikler: <b>{', '.join(matches)}</b></p>
                    </div>
                """, unsafe_allow_html=True)
        
        if not found_any:
            st.balloons()
            st.success("✅ HARİKA! Girdiğiniz metinde tanımlı bir alerjen riski bulunamadı. Afiyet olsun!")

# FOOTER (ALT BİLGİ)
st.markdown("<br><br><hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #999 !important; font-size: 16px;'>🛡️ Alerjen Avcısı v2.0 - Kullanıcı Dostu Sağlık Asistanı</p>", unsafe_allow_html=True)
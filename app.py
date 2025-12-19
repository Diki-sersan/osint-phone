import streamlit as st
import phonenumbers
from phonenumbers import geocoder, carrier, timezone

# --- Tampilan Dark Web Style ---
st.set_page_config(page_title="VAULT OSINT PRO", page_icon="💀", layout="wide")
st.markdown("""
    <style>
    .main { background-color: #000000; color: #00FF00; }
    stButton>button { width: 100%; background-color: #ff0000; color: white; border-radius: 10px; height: 3em; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: red;'>💀 VAULT OSINT: JEJAK DIGITAL BRUTAL 💀</h1>", unsafe_allow_html=True)
st.write("---")

# --- Input Area ---
col_in, col_empty = st.columns([2, 1])
with col_in:
    num_input = st.text_input("MASUKKAN NOMOR HP TARGET (Wajib +62):", placeholder="+628123456789")

if st.button("EKSTRAKSI JEJAK DIGITAL"):
    if num_input.startswith('+'):
        try:
            # 1. Analisa Sistem Telekomunikasi
            parsed = phonenumbers.parse(num_input)
            loc = geocoder.description_for_number(parsed, "id")
            isp = carrier.name_for_number(parsed, "id")
            tz = timezone.time_zones_for_number(parsed)
            
            st.subheader("📊 Data Registrasi Provider")
            c1, c2, c3 = st.columns(3)
            c1.metric("LOKASI", loc)
            c2.metric("PROVIDER", isp)
            c3.metric("TIMEZONE", tz[0])

            st.write("---")

            # 2. Fitur Brutal: Social Media & Database Leak
            st.subheader("🕵️‍♂️ Hasil Penelusuran Deep Web & Sosmed")
            
            clean_num = num_input.replace('+', '')
            
            # Link khusus pencarian akun yang terikat nomor
            targets = {
                "🔴 GOOGLE DORKING (Cari File Sensitif)": f"https://www.google.com/search?q=%22{num_input}%22+OR+%22{clean_num}%22+filetype:pdf+OR+filetype:xlsx",
                "🔵 FACEBOOK ID (Cari Profil Terkait)": f"https://www.facebook.com/search/top/?q={clean_num}",
                "📸 INSTAGRAM FOOTPRINT": f"https://www.google.com/search?q=site:instagram.com+%22{clean_num}%22",
                "🐦 TWITTER/X ARCHIVE": f"https://twitter.com/search?q={clean_num}&src=typed_query",
                "💀 LEAKCHECK (Database Kebocoran Data)": f"https://leakcheck.io/search?type=phone&check={clean_num}",
                "💬 WHATSAPP DIRECT (Cek Profil/Foto)": f"https://wa.me/{clean_num}",
                "📍 SYNC.ME (Cek Nama Asli Global)": f"https://sync.me/search/?number={clean_num}",
                "🔍 TRUECALLER WEB": f"https://www.truecaller.com/search/id/{clean_num}"
            }

            # Menampilkan dalam grid yang rapi
            col_a, col_b = st.columns(2)
            for i, (name, link) in enumerate(targets.items()):
                if i % 2 == 0:
                    col_a.markdown(f"**[{name}]({link})**")
                else:
                    col_b.markdown(f"**[{name}]({link})**")

            st.write("---")
            st.warning("⚠️ KLIK SEMUA LINK DI ATAS UNTUK MENGUMPULKAN POTONGAN JEJAK DIGITAL TARGET.")
            
        except:
            st.error("Gagal memproses nomor. Pastikan format benar (Contoh: +628xxx)")
    else:
        st.error("Gunakan kode negara! (Contoh: +62)")

# --- Fitur Tambahan: IP Tracker & Map ---
st.sidebar.title("🛠️ Tool Tambahan")
st.sidebar.info("Gunakan menu ini untuk tracking pendukung.")
if st.sidebar.button("Generate IP Logger"):
    st.sidebar.code("https://iplogger.org/", language="text")
    st.sidebar.write("Kirim link iplogger ke target, lalu masukkan IP-nya di sini nanti.")
st.subheader("📧 Email Discovery (Manual Scout)")
clean_num = num_input.replace('+', '')

email_targets = {
    "🔍 Cek Sensor Email di Google": f"https://accounts.google.com/signin/v2/recoveryidentifier?flowName=GlifWebSignIn&flowEntry=ServiceLogin",
    "🕵️ Cari Email via Username (EPIOS)": f"https://epieos.com/?q={clean_num}",
    "⚡ Cek Akun Terdaftar (Holehe Web)": f"https://www.social-searcher.com/social-networks-search/?q={num_input}"
}

for name, link in email_targets.items():
    st.markdown(f"**[{name}]({link})**")

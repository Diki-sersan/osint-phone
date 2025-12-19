import streamlit as st
import phonenumbers
from phonenumbers import geocoder, carrier

# Tampilan Hacker Dark Mode
st.markdown("<h1 style='text-align: center; color: red;'>🕵️‍♂️ OSINT BRUTAL TRACKER</h1>", unsafe_allow_html=True)
st.write("---")

num_input = st.text_input("MASUKKAN NOMOR HP (Contoh: +62812xxx):")

if st.button("MULAI ANALISA"):
    if num_input:
        try:
            # Analisa Provider & Lokasi
            parsed = phonenumbers.parse(num_input)
            loc = geocoder.description_for_number(parsed, "id")
            isp = carrier.name_for_number(parsed, "id")
            
            st.error(f"📍 LOKASI REGISTRASI: {loc}")
            st.warning(f"📱 PROVIDER: {isp}")

            # Link Investigasi Brutal (OSINT Shortcuts)
            st.subheader("🔗 LINK INVESTIGASI JEJAK DIGITAL")
            
            # Google Dorking: Cari nomor di seluruh file publik internet
            g_dork = f"https://www.google.com/search?q=%22{num_input}%22+OR+%22{num_input.replace('+', '')}%22"
            # LeakCheck: Cek apakah nomor ini ada di database kebocoran data
            leak = f"https://leakcheck.io/search?type=phone&check={num_input.replace('+', '')}"
            # Instagram Search (lewat Google Search khusus Instagram)
            ig_check = f"https://www.google.com/search?q=site:instagram.com+%22{num_input}%22"

            st.markdown(f"👉 [CEK SEMUA FILE DI GOOGLE (DORKING)]({g_dork})")
            st.markdown(f"👉 [CEK KEBOCORAN DATA / LEAKED DB]({leak})")
            st.markdown(f"👉 [CEK AKUN INSTAGRAM TERKAIT]({ig_check})")

        except:
            st.error("Format salah! Wajib pake +62 di depan.")

import streamlit as st

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# --- Aplikasi Streamlit ---
st.set_page_config(page_title="Caesar Cipher", page_icon="🔐", layout="centered")

st.title("🔐 Caesar Cipher")
st.write("Aplikasi sederhana untuk **enkripsi & dekripsi** menggunakan Caesar Cipher.")

# Input form
with st.form("caesar_form"):
    plaintext = st.text_area("Masukkan teks:", "")
    shift = st.number_input("Masukkan shift (angka):", min_value=1, max_value=25, value=3)
    option = st.radio("Pilih operasi:", ("Enkripsi", "Dekripsi"))
    submit = st.form_submit_button("Proses")

if submit:
    if option == "Enkripsi":
        hasil = caesar_encrypt(plaintext, shift)
        st.success(f"🔒 Hasil Enkripsi:\n\n{hasil}")
    else:
        hasil = caesar_decrypt(plaintext, shift)
        st.success(f"🔓 Hasil Dekripsi:\n\n{hasil}")

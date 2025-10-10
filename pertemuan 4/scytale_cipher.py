import streamlit as st
import math

# --- Fungsi Enkripsi Scytale ---
def scytale_encrypt(text, key):
    text = text.replace(" ", "")  # hilangkan spasi
    ciphertext = ""
    for i in range(key):
        ciphertext += text[i::key]  # ambil setiap huruf ke-i dengan step key
    return ciphertext

# --- Fungsi Dekripsi Scytale ---
def scytale_decrypt(ciphertext, key):
    length = len(ciphertext)
    cols = math.ceil(length / key)
    rows = key
    num_shaded_boxes = (cols * rows) - length

    plaintext = [""] * cols
    col = 0
    row = 0

    for symbol in ciphertext:
        plaintext[col] += symbol
        col += 1
        if (col == cols) or (col == cols - 1 and row >= rows - num_shaded_boxes):
            col = 0
            row += 1
    return "".join(plaintext)

# --- Aplikasi Streamlit ---
st.set_page_config(page_title="Scytale Cipher", page_icon="🌀", layout="centered")

st.title("🌀 Scytale Cipher")
st.write("Aplikasi sederhana untuk **enkripsi & dekripsi** menggunakan Scytale Cipher (transposisi).")

# Input form
with st.form("scytale_form"):
    plaintext = st.text_area("Masukkan teks:", "")
    key = st.number_input("Masukkan key (jumlah kolom):", min_value=2, max_value=50, value=4)
    option = st.radio("Pilih operasi:", ("Enkripsi", "Dekripsi"))
    submit = st.form_submit_button("Proses")

if submit:
    if option == "Enkripsi":
        hasil = scytale_encrypt(plaintext, key)
        st.success(f"🔒 Hasil Enkripsi:\n\n{hasil}")
    else:
        hasil = scytale_decrypt(plaintext, key)
        st.success(f"🔓 Hasil Dekripsi:\n\n{hasil}")

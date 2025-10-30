import streamlit as st
from math import gcd

# --- Fungsi utilitas dasar ---
def mod_inverse(a, m):
    """Cari invers modulo m dari a (a^-1 mod m)"""
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None  # jika tidak ada inverse (tidak coprime)

# --- Enkripsi Affine Cipher ---
def affine_encrypt(text, a, b):
    result = ""
    for char in text.upper():
        if char.isalpha():
            x = ord(char) - 65
            encrypted = (a * x + b) % 26
            result += chr(encrypted + 65)
        else:
            result += char
    return result

# --- Dekripsi Affine Cipher ---
def affine_decrypt(cipher, a, b):
    result = ""
    a_inv = mod_inverse(a, 26)
    if a_inv is None:
        return "Error: nilai 'a' tidak memiliki inverse modulo 26."
    for char in cipher.upper():
        if char.isalpha():
            y = ord(char) - 65
            decrypted = (a_inv * (y - b)) % 26
            result += chr(decrypted + 65)
        else:
            result += char
    return result

# --- Aplikasi Streamlit ---
st.set_page_config(page_title="Affine Cipher", page_icon="🔢", layout="centered")

st.title("🔢 Affine Cipher")
st.write("""
Aplikasi untuk **enkripsi dan dekripsi** menggunakan **Affine Cipher**.  
Rumus:  
- Enkripsi: E(x) = (a×x + b) mod 26  
- Dekripsi: D(x) = a⁻¹×(x - b) mod 26  
""")

with st.form("affine_form"):
    text = st.text_area("Masukkan teks:", "")
    a = st.number_input("Masukkan nilai a (harus coprime dengan 26):", min_value=1, max_value=25, value=5)
    b = st.number_input("Masukkan nilai b:", min_value=0, max_value=25, value=8)
    option = st.radio("Pilih operasi:", ("Enkripsi", "Dekripsi"))
    submit = st.form_submit_button("Proses")

if submit:
    # Validasi coprime
    if gcd(a, 26) != 1:
        st.error("Nilai 'a' tidak coprime dengan 26, silakan pilih nilai lain seperti 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25.")
    else:
        if option == "Enkripsi":
            hasil = affine_encrypt(text, a, b)
            st.success(f"🔒 Hasil Enkripsi:\n\n{hasil}")
        else:
            hasil = affine_decrypt(text, a, b)
            st.success(f"🔓 Hasil Dekripsi:\n\n{hasil}")

        st.write("---")
        st.write("**Catatan:**")
        st.write("- Hanya huruf A–Z yang diproses.")
        st.write("- Nilai 'a' harus **coprime dengan 26** agar dapat didekripsi.")
        st.write("- Huruf kecil akan otomatis diubah menjadi huruf besar.")

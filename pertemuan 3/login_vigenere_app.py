import streamlit as st

# Fungsi Vigenere Cipher
def vigenere_encrypt(plaintext, key):
    result = ""
    key = key.lower()
    key_index = 0

    for char in plaintext:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            shift = ord(key[key_index % len(key)]) - 97
            encrypted_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            result += encrypted_char
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(ciphertext, key):
    result = ""
    key = key.lower()
    key_index = 0

    for char in ciphertext:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            shift = ord(key[key_index % len(key)]) - 97
            decrypted_char = chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
            result += decrypted_char
            key_index += 1
        else:
            result += char
    return result


# ---------------- STREAMLIT APP ----------------
st.set_page_config(page_title="Login Vigenere", page_icon="🔐", layout="centered")

st.title("🔐 Sistem Login dengan Vigenere Cipher")

# Simulasi database user (username + password terenkripsi)
# password asli: "rahasia"
# key enkripsi: "kunci"
DB_KEY = "kunci"
db_users = {
    "eko": vigenere_encrypt("rahasia", DB_KEY),
    "admin": vigenere_encrypt("password", DB_KEY),
}

# Form Login
with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submit = st.form_submit_button("Login")

if submit:
    if username in db_users:
        # Enkripsi password input dengan key yang sama
        encrypted_input = vigenere_encrypt(password, DB_KEY)
        if encrypted_input == db_users[username]:
            st.success(f"✅ Login berhasil! Selamat datang, {username}")
        else:
            st.error("❌ Password salah!")
    else:
        st.error("❌ Username tidak ditemukan!")

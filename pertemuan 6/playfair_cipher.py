import streamlit as st
import pandas as pd

# --- Utility: Buat tabel kunci 5x5 ---
def generate_key_table(key):
    # Normalisasi key: huruf besar, hapus non-alpha, J->I
    key = "".join([c.upper() for c in key if c.isalpha()])
    key = key.replace("J", "I")
    seen = []
    for ch in key:
        if ch not in seen:
            seen.append(ch)

    # Tambahkan sisa alfabet (A..Z tanpa J)
    for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        if c == "J":
            continue
        if c not in seen:
            seen.append(c)

    # Buat matriks 5x5 dan peta posisi
    table = [seen[i*5:(i+1)*5] for i in range(5)]
    pos = {table[r][c]: (r, c) for r in range(5) for c in range(5)}
    return table, pos

# --- Preprocessing teks: ambil hanya huruf, J->I, buat digraphs ---
def preprocess_text(text):
    filtered = [c.upper() for c in text if c.isalpha()]
    filtered = ["I" if c == "J" else c for c in filtered]

    digraphs = []
    i = 0
    while i < len(filtered):
        a = filtered[i]
        b = filtered[i+1] if i+1 < len(filtered) else None

        if b is None:
            # padding jika huruf tunggal tersisa
            digraphs.append((a, "X"))
            i += 1
        elif a == b:
            # jika huruf sama, sisipkan 'X' setelah a
            digraphs.append((a, "X"))
            i += 1
        else:
            digraphs.append((a, b))
            i += 2
    return digraphs

# --- Enkripsi Playfair ---
def playfair_encrypt(plaintext, key):
    table, pos = generate_key_table(key)
    digraphs = preprocess_text(plaintext)
    ciphertext = []

    for a, b in digraphs:
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:
            # sama baris -> geser kolom ke kanan
            ca2 = (ca + 1) % 5
            cb2 = (cb + 1) % 5
            ciphertext.append(table[ra][ca2])
            ciphertext.append(table[rb][cb2])
        elif ca == cb:
            # sama kolom -> geser baris ke bawah
            ra2 = (ra + 1) % 5
            rb2 = (rb + 1) % 5
            ciphertext.append(table[ra2][ca])
            ciphertext.append(table[rb2][cb])
        else:
            # rectangle swap kolom
            ciphertext.append(table[ra][cb])
            ciphertext.append(table[rb][ca])

    return "".join(ciphertext)

# --- Dekripsi Playfair ---
def playfair_decrypt(ciphertext, key):
    table, pos = generate_key_table(key)
    # Pastikan ciphertext bersih: hanya huruf A-Z
    filtered = [c.upper() for c in ciphertext if c.isalpha()]
    # buat digraph langsung (diasumsikan ciphertext valid/dibuat oleh fungsi enkripsi)
    digraphs = [(filtered[i], filtered[i+1]) for i in range(0, len(filtered), 2)]

    plaintext = []
    for a, b in digraphs:
        ra, ca = pos[a]
        rb, cb = pos[b]
        if ra == rb:
            # sama baris -> geser kolom ke kiri
            ca2 = (ca - 1) % 5
            cb2 = (cb - 1) % 5
            plaintext.append(table[ra][ca2])
            plaintext.append(table[rb][cb2])
        elif ca == cb:
            # sama kolom -> geser baris ke atas
            ra2 = (ra - 1) % 5
            rb2 = (rb - 1) % 5
            plaintext.append(table[ra2][ca])
            plaintext.append(table[rb2][cb])
        else:
            # rectangle swap kolom
            plaintext.append(table[ra][cb])
            plaintext.append(table[rb][ca])

    return "".join(plaintext)

# --- Streamlit App ---
st.set_page_config(page_title="Playfair Cipher", page_icon="🔐", layout="centered")
st.title("🔐 Playfair Cipher")
st.write("Enkripsi & Dekripsi menggunakan Playfair Cipher.\n\nCatatan: J → I, hanya huruf A–Z diproses. Karakter non-huruf diabaikan.")

with st.form("playfair_form"):
    key = st.text_input("Masukkan kata kunci (key):", value="SECRET")
    text = st.text_area("Masukkan teks:", "")
    option = st.radio("Pilih operasi:", ("Enkripsi", "Dekripsi"))
    show_table = st.checkbox("Tampilkan matriks kunci 5×5", value=True)
    submit = st.form_submit_button("Proses")

if submit:
    if not key or not any(ch.isalpha() for ch in key):
        st.error("Masukkan kata kunci yang berisi minimal 1 huruf.")
    else:
        table, pos = generate_key_table(key)
        if show_table:
            # tampilkan matriks sebagai tabel
            df = pd.DataFrame(table)
            st.write("**Matriks Kunci (5×5)**")
            st.table(df)

        if option == "Enkripsi":
            result = playfair_encrypt(text, key)
            st.success(f"🔒 Hasil Enkripsi:\n\n{result}")
        else:
            result = playfair_decrypt(text, key)
            st.success(f"🔓 Hasil Dekripsi:\n\n{result}")

        # Tampilkan info pra-proses singkat
        st.write("---")
        st.write("**Catatan preprocessing:**")
        st.write("- Semua huruf diubah ke huruf besar.")
        st.write("- Huruf 'J' digantikan menjadi 'I'.")
        st.write("- Karakter non-huruf diabaikan saat proses.")
        st.write("- Untuk pasangan huruf sama, disisipkan 'X'.")
        st.write("- Jika panjang teks ganjil, ditambahkan 'X' sebagai padding.")

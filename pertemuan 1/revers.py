def reverse_string_encrypt(text):
  """
  Fungsi untuk "mengenkripsi" teks dengan membalik urutan karakternya.
  """
  return text[::-1]

def reverse_string_decrypt(text):
  """
  Fungsi untuk mendekripsi teks dengan membalik urutan karakternya.
  """
  return text[::-1]

# Contoh penggunaan
if __name__ == "__main__":
  plaintext = "Budi pergi ke pasar."
  
  # Enkripsi
  encrypted_text = reverse_string_encrypt(plaintext)
  print(f"Teks Asli: {plaintext}")
  print(f"Teks Terenkripsi: {encrypted_text}")
  
  # Dekripsi
  decrypted_text = reverse_string_decrypt(encrypted_text)
  print(f"Teks Terdekripsi: {decrypted_text}")
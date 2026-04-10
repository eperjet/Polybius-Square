def generate_polybius_table():
    table = {
        'A': '11', 'B': '12', 'C': '13', 'D': '14', 'E': '15',
        'F': '21', 'G': '22', 'H': '23', 'I': '24', 'J': '25',
        'K': '26', 'L': '31', 'M': '32', 'N': '33', 'O': '34',
        'P': '35', 'Q': '41', 'R': '42', 'S': '43', 'T': '44',
        'U': '45', 'V': '51', 'W': '52', 'X': '53', 'Y': '54', 'Z': '55'
    }
    return table

def encrypt_polybius(text):
    table = generate_polybius_table()
    text = text.upper().replace(" ", "") # Bersihkan spasi dan ubah ke kapital
    encrypted_text = ""
    
    for char in text:
        if char in table:
            encrypted_text += table[char] + " "
            
    return encrypted_text.strip()

pesan = "fikran informatika"
hasil = encrypt_polybius(pesan)

print(f"Pesan Asli: {pesan}")
print(f"Hasil Enkripsi: {hasil}")
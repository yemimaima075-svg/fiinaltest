# Contoh sederhana tipe data string

# Deklarasi variabel string
nama = "Yemima"
jurusan = "sistem informasi"

# Menampilkan nilai variabel
print("Nama saya:", nama)
print("Jurusan saya:", jurusan)

# Operasi dengan string
gabungan = nama + " dari " + jurusan
ulang_nama = nama * 3  # mengulang string 3 kali

print("\n=== Hasil Operasi String ===")
print("Gabungan string:", gabungan)
print("Nama diulang 3 kali:", ulang_nama)

# Mengecek panjang string
print("\nPanjang nama:", len(nama))

# Mengecek tipe data
print("Tipe data nama:", type(nama))
print("Tipe data jurusan:", type(jurusan))

#hasil modifikasi 
# Contoh sederhana tipe data string (versi modifikasi)

# Deklarasi variabel string
nama = "Yemima"
jurusan = "sistem informasi"

print("=== DATA AWAL ===")
print(f"Nama saya     : {nama}")
print(f"Jurusan saya  : {jurusan}")

# Operasi pada string
gabungan = f"{nama} dari {jurusan}"
ulang_nama = (nama + " ") * 3  # ulang dengan spasi agar rapi

print("\n=== HASIL OPERASI STRING ===")
print(f"Gabungan string      : {gabungan}")
print(f"Nama diulang 3 kali  : {ulang_nama}")

# Mengecek panjang string
print("\n=== INFORMASI STRING ===")
print(f"Panjang nama         : {len(nama)} karakter")

# Mengecek tipe data
print(f"Tipe data 'nama'     : {type(nama)}")
print(f"Tipe data 'jurusan'  : {type(jurusan)}")

# Tambahan: input string dari user
print("\n=== INPUT PENGGUNA ===")
hobi = input("Masukkan hobi Anda: ")
print(f"Hobi Anda adalah: {hobi}")

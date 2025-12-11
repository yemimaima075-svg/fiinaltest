# Contoh sederhana tipe data integer

# Deklarasi variabel integer
umur = 25
jumlah_buku = 10

# Menampilkan nilai variabel
print("Umur saya:", umur)
print("Jumlah buku:", jumlah_buku)

# Operasi matematika dengan integer
total = umur + jumlah_buku
selisih = umur - jumlah_buku
perkalian = umur * jumlah_buku
pembagian = umur // jumlah_buku  # pembagian integer

print("Total umur + jumlah buku:", total)
print("Selisih umur - jumlah buku:", selisih)
print("Perkalian umur * jumlah buku:", perkalian)
print("Pembagian integer umur // jumlah buku:", pembagian)

# Mengecek tipe data
print("Tipe data umur:", type(umur))
print("Tipe data jumlah_buku:", type(jumlah_buku))

#Hasil Modifikasi
# Contoh sederhana tipe data integer (versi modifikasi)

# Deklarasi variabel integer
umur = 25
jumlah_buku = 10

# Menampilkan nilai variabel
print("=== DATA AWAL ===")
print(f"Umur saya: {umur}")
print(f"Jumlah buku: {jumlah_buku}")

# Operasi matematika dengan integer
total = umur + jumlah_buku
selisih = umur - jumlah_buku
perkalian = umur * jumlah_buku
pembagian = umur // jumlah_buku  # pembagian bulat

print("\n=== HASIL OPERASI MATEMATIKA ===")
print(f"Total (umur + jumlah_buku): {total}")
print(f"Selisih (umur - jumlah_buku): {selisih}")
print(f"Perkalian (umur * jumlah_buku): {perkalian}")
print(f"Pembagian bulat (umur // jumlah_buku): {pembagian}")

# Mengecek tipe data
print("\n=== TIPE DATA ===")
print(f"Tipe data 'umur'        : {type(umur)}")
print(f"Tipe data 'jumlah_buku' : {type(jumlah_buku)}")

# Fitur tambahan: input integer dari user
print("\n=== INPUT USER ===")
tahun_sekarang = 2025
tahun_lahir = int(input("Masukkan tahun lahir Anda: "))
umur_hitung = tahun_sekarang - tahun_lahir

print(f"Umur Anda sekarang adalah: {umur_hitung} tahun")

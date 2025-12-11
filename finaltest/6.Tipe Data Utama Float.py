# Contoh sederhana tipe data float

# Deklarasi variabel float
suhu = 36.7
berat_badan = 48.5

# Menampilkan nilai variabel
print("Suhu tubuh:", suhu)
print("Berat badan:", berat_badan)

# Operasi dengan float
penjumlahan = suhu + berat_badan
selisih = suhu - berat_badan
perkalian = suhu * 2
pembagian = berat_badan / 2

print("\n=== Hasil Operasi Float ===")
print("Penjumlahan:", penjumlahan)
print("Selisih:", selisih)
print("Perkalian:", perkalian)
print("Pembagian:", pembagian)

# Mengecek tipe data
print("\nTipe data suhu:", type(suhu))
print("Tipe data berat_badan:", type(berat_badan))

#hasil modifikasi
# Contoh sederhana tipe data float (versi modifikasi)

# Deklarasi variabel float
suhu = 36.7
berat_badan = 48.5

print("=== DATA AWAL ===")
print(f"Suhu tubuh   : {suhu} °C")
print(f"Berat badan  : {berat_badan} kg")

# Operasi float
penjumlahan = suhu + berat_badan
selisih = suhu - berat_badan
perkalian = suhu * 2
pembagian = berat_badan / 2

print("\n=== HASIL OPERASI FLOAT ===")
print(f"Penjumlahan (suhu + berat) : {penjumlahan}")
print(f"Selisih (suhu - berat)     : {selisih}")
print(f"Perkalian (suhu * 2)       : {perkalian}")
print(f"Pembagian (berat / 2)      : {pembagian}")

# Mengecek tipe data
print("\n=== TIPE DATA ===")
print(f"Tipe data 'suhu'        : {type(suhu)}")
print(f"Tipe data 'berat_badan' : {type(berat_badan)}")

# Tambahan: input float dari user
print("\n=== INPUT PENGGUNA ===")
suhu_baru = float(input("Masukkan suhu terbaru Anda: "))
print(f"Suhu baru yang Anda masukkan adalah: {suhu_baru} °C")

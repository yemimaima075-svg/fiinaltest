# Membuat array satu dimensi
buah = ["apel", "mangga", "jeruk", "pisang"]

# Menampilkan seluruh isi array
print("Daftar buah:", buah)

# Menampilkan elemen berdasarkan index
print("Buah pertama:", buah[0])
print("Buah terakhir:", buah[-1])

# Menambah elemen ke dalam array
buah.append("anggur")
print("Setelah ditambah:", buah)

# Mengubah elemen
buah[1] = "durian"
print("Setelah diubah:", buah)

# Menghapus elemen berdasarkan nama
buah.remove("jeruk")
print("Setelah dihapus:", buah)

# Mengambil jumlah data
print("Jumlah buah:", len(buah))

#hasil modifikasi
# Membuat array satu dimensi
buah = ["apel", "mangga", "jeruk", "pisang"]

print("=== DATA AWAL ===")
for b in buah:
    print("-", b)

# Menampilkan elemen berdasarkan index
print("\nBuah pertama :", buah[0])
print("Buah terakhir:", buah[-1])

# Menambah elemen ke dalam array
buah.append("anggur")
print("\n=== SETELAH DITAMBAH ===")
print(buah)

# Mengubah elemen tertentu
buah[1] = "durian"
print("\n=== SETELAH DIUBAH ===")
print(buah)

# Menghapus elemen
if "jeruk" in buah:
    buah.remove("jeruk")
print("\n=== SETELAH DIHAPUS ===")
print(buah)

# Mencari elemen
cari = "pisang"
if cari in buah:
    print(f"\n'{cari}' ditemukan di index ke-{buah.index(cari)}")
else:
    print(f"\n'{cari}' tidak ditemukan")

# Menampilkan jumlah elemen
print("\nJumlah buah saat ini:", len(buah))

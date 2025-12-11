# Membuat array dua dimensi
nilai = [
    [80, 85, 90],   # Baris 0
    [75, 88, 92],   # Baris 1
    [60, 70, 78]    # Baris 2
]

# Menampilkan seluruh isi array dua dimensi
print("Data Nilai:")
for baris in nilai:
    print(baris)

# Mengakses elemen tertentu
print("\nNilai pada baris 1 kolom 2:", nilai[1][2])

# Mengubah elemen
nilai[0][1] = 95
print("\nSetelah diubah nilai[0][1]:")
print(nilai[0])

# Menambah satu baris baru
nilai.append([88, 90, 93])
print("\nSetelah menambah baris baru:")
for baris in nilai:
    print(baris)

# Menampilkan nilai dengan format tabel
print("\nTabel Nilai:")
for i in range(len(nilai)):
    for j in range(len(nilai[i])):
        print(nilai[i][j], end="\t")
    print()

#Hasil Modifikasi
# Membuat array dua dimensi
nilai = [
    [80, 85, 90],   # Baris 0
    [75, 88, 92],   # Baris 1
    [60, 70, 78]    # Baris 2
]

print("=== DATA NILAI AWAL ===")
for baris in nilai:
    print(baris)

# Mengakses elemen tertentu
print("\nNilai pada baris 1 kolom 2:", nilai[1][2])

# Mengubah elemen
nilai[0][1] = 95
print("\n=== SETELAH MENGUBAH nilai[0][1] ===")
print(nilai[0])

# Menambah satu baris baru
nilai.append([88, 90, 93])
print("\n=== SETELAH MENAMBAH BARIS BARU ===")
for baris in nilai:
    print(baris)

# Menambah kolom baru di setiap baris (contoh: nilai tambahan)
for baris in nilai:
    baris.append(100)

print("\n=== SETELAH MENAMBAH 1 KOLOM BARU DI SETIAP BARIS ===")
for baris in nilai:
    print(baris)

# Menampilkan nilai dalam bentuk tabel
print("\n=== TABEL NILAI ===")
for i in range(len(nilai)):
    for j in range(len(nilai[i])):
        print(nilai[i][j], end="\t")
    print()

# Menghitung rata-rata tiap baris
print("\n=== RATA-RATA TIAP BARIS ===")
for i in range(len(nilai)):
    rata = sum(nilai[i]) / len(nilai[i])
    print(f"Rata-rata baris {i}: {rata:.2f}")

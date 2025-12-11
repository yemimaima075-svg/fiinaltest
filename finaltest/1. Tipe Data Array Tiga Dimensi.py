# Membuat array tiga dimensi
# Struktur: [kelas][siswa][nilai]
nilai = [
    [   # Kelas 0
        [80, 85, 90],   # Siswa 0
        [75, 88, 92]    # Siswa 1
    ],
    [   # Kelas 1
        [60, 70, 78],   # Siswa 0
        [82, 87, 89]    # Siswa 1
    ]
]

# Menampilkan seluruh isi array 3D
print("=== DATA NILAI 3D ===")
for i in range(len(nilai)):
    print(f"\nKelas {i}:")
    for j in range(len(nilai[i])):
        print(f"  Siswa {j}: {nilai[i][j]}")

# Mengakses elemen tertentu
print("\nNilai Kelas 1, Siswa 0, Kolom 2 =", nilai[1][0][2])

# Mengubah elemen
nilai[0][1][1] = 95
print("\nSetelah diubah nilai[0][1][1] =", nilai[0][1][1])

# Menambahkan data baru
nilai[0].append([90, 91, 92])  # Tambah siswa baru di kelas 0

print("\n=== Setelah Menambah Siswa Baru di Kelas 0 ===")
for j in range(len(nilai[0])):
    print("  Siswa", j, ":", nilai[0][j])

# Menampilkan array 3D dengan format tabel
print("\n=== TAMPILAN TABEL 3D ===")
for i in range(len(nilai)):
    print(f"\nKelas {i}")
    for j in range(len(nilai[i])):
        for k in range(len(nilai[i][j])):
            print(nilai[i][j][k], end="\t")
        print()

#hasil modifikasi
# Membuat array tiga dimensi
# Struktur: [kelas][siswa][nilai]
nilai = [
    [   # Kelas 0
        [80, 85, 90],   # Siswa 0
        [75, 88, 92]    # Siswa 1
    ],
    [   # Kelas 1
        [60, 70, 78],   # Siswa 0
        [82, 87, 89]    # Siswa 1
    ]
]

# Fungsi untuk menampilkan array 3D
def tampilkan_nilai(nilai):
    for i in range(len(nilai)):
        print(f"\nKelas {i}:")
        for j in range(len(nilai[i])):
            print(f"  Siswa {j}: {nilai[i][j]}")

# Menampilkan seluruh isi array 3D
print("=== DATA NILAI 3D AWAL ===")
tampilkan_nilai(nilai)

# Mengakses elemen tertentu
kelas, siswa, kolom = 1, 0, 2
print(f"\nNilai Kelas {kelas}, Siswa {siswa}, Kolom {kolom} =", nilai[kelas][siswa][kolom])

# Mengubah elemen
nilai[0][1][1] = 95
print("\n=== SETELAH MENGUBAH nilai[0][1][1] ===")
tampilkan_nilai(nilai)

# Menambahkan siswa baru di kelas 0
nilai[0].append([90, 91, 92])
print("\n=== SETELAH MENAMBAH SISWA BARU DI KELAS 0 ===")
tampilkan_nilai(nilai)

# Menampilkan array 3D dalam format tabel
print("\n=== TABEL NILAI 3D ===")
for i in range(len(nilai)):
    print(f"\nKelas {i}")
    for j in range(len(nilai[i])):
        for k in range(len(nilai[i][j])):
            print(nilai[i][j][k], end="\t")
        print()

# Menghitung rata-rata nilai tiap siswa
print("\n=== RATA-RATA NILAI TIAP SISWA ===")
for i in range(len(nilai)):
    print(f"\nKelas {i}")
    for j in range(len(nilai[i])):
        rata = sum(nilai[i][j]) / len(nilai[i][j])
        print(f"  Siswa {j}: {rata:.2f}")

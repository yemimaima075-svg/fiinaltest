# Array harus dalam kondisi terurut
data = [10, 20, 30, 40, 50, 60, 70]

# Elemen yang dicari
cari = 40

# Binary Search
def binary_search(arr, target):
    kiri = 0
    kanan = len(arr) - 1

    while kiri <= kanan:
        mid = (kiri + kanan) // 2  # index tengah
        if arr[mid] == target:
            return mid  # ketemu, kembalikan index
        elif arr[mid] < target:
            kiri = mid + 1
        else:
            kanan = mid - 1
    return -1  # tidak ketemu

# Menjalankan binary search
hasil = binary_search(data, cari)

# Menampilkan hasil
if hasil != -1:
    print(f"Data {cari} ditemukan di index ke-{hasil}")
else:
    print(f"Data {cari} tidak ditemukan")

#Hasil modifikasi
# Fungsi Binary Search
def binary_search(arr, target):
    kiri = 0
    kanan = len(arr) - 1

    while kiri <= kanan:
        mid = (kiri + kanan) // 2
        print(f"Mencari... Kiri={kiri}, Kanan={kanan}, Mid={mid}, Nilai Mid={arr[mid]}")
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            kiri = mid + 1
        else:
            kanan = mid - 1
    return -1

# Input array dari user (harus urut)
data_input = input("Masukkan elemen array yang sudah terurut, pisahkan dengan spasi: ")
data = list(map(int, data_input.split()))

# Input elemen yang dicari
cari = int(input("Masukkan elemen yang ingin dicari: "))

# Menjalankan Binary Search
hasil = binary_search(data, cari)

# Menampilkan hasil
if hasil != -1:
    print(f"\nData {cari} ditemukan di index ke-{hasil}")
else:
    print(f"\nData {cari} tidak ditemukan")

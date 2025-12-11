# Array harus dalam kondisi terurut
data = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

# Elemen yang dicari
cari = 70

# Fungsi Interpolation Search
def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high and target >= arr[low] and target <= arr[high]:
        # Menghitung posisi perkiraan
        pos = low + ((high - low) * (target - arr[low])) // (arr[high] - arr[low])
        
        print(f"Mencari... Low={low}, High={high}, Pos={pos}, Nilai Pos={arr[pos]}")

        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1

# Menjalankan Interpolation Search
hasil = interpolation_search(data, cari)

# Menampilkan hasil
if hasil != -1:
    print(f"\nData {cari} ditemukan di index ke-{hasil}")
else:
    print(f"\nData {cari} tidak ditemukan")

#Hasil Modifikasi
# Fungsi Interpolation Search
def interpolation_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high and target >= arr[low] and target <= arr[high]:
        pos = low + ((high - low) * (target - arr[low])) // (arr[high] - arr[low])
        print(f"Mencari... Low={low}, High={high}, Pos={pos}, Nilai Pos={arr[pos]}")
        
        if arr[pos] == target:
            return pos
        elif arr[pos] < target:
            low = pos + 1
        else:
            high = pos - 1
    return -1

# Input array dari user (harus terurut)
data_input = input("Masukkan elemen array yang sudah terurut, pisahkan dengan spasi: ")
data = list(map(int, data_input.split()))

# Input elemen yang dicari
cari = int(input("Masukkan elemen yang ingin dicari: "))

# Menjalankan Interpolation Search
hasil = interpolation_search(data, cari)

# Menampilkan hasil
if hasil != -1:
    print(f"\nData {cari} ditemukan di index ke-{hasil}")
else:
    print(f"\nData {cari} tidak ditemukan")

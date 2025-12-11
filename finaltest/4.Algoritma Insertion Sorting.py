# Array yang akan diurutkan
data = [64, 25, 12, 22, 11]

print("Data awal:", data)

# Selection Sort
n = len(data)
for i in range(n):
    # Anggap elemen i adalah yang terkecil
    min_idx = i
    for j in range(i+1, n):
        if data[j] < data[min_idx]:
            min_idx = j
    # Tukar elemen terkecil dengan elemen i
    data[i], data[min_idx] = data[min_idx], data[i]
    print(f"Iterasi {i+1}: {data}")

print("Data setelah diurutkan:", data)

#Hasil Modifikasi
# Input array dari user
data_input = input("Masukkan elemen array yang akan diurutkan, pisahkan dengan spasi: ")
data = list(map(int, data_input.split()))

print("\nData awal:", data)

# Selection Sort dengan detail langkah
n = len(data)
for i in range(n):
    min_idx = i
    print(f"\nIterasi {i+1}:")
    for j in range(i+1, n):
        print(f"  Membandingkan {data[j]} dengan {data[min_idx]}")
        if data[j] < data[min_idx]:
            min_idx = j
            print(f"  Elemen terkecil saat ini: {data[min_idx]}")
    # Tukar elemen terkecil dengan elemen posisi i
    if min_idx != i:
        data[i], data[min_idx] = data[min_idx], data[i]
        print(f"  Ditukar {data[min_idx]} dengan {data[i]} → {data}")
    else:
        print("  Tidak ada pertukaran diperlukan")

print("\nData setelah diurutkan:", data)

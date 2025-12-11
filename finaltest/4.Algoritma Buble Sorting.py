# Array yang akan diurutkan
data = [64, 34, 25, 12, 22, 11, 90]

print("Data awal:", data)

# Bubble Sort
n = len(data)
for i in range(n):
    # Setiap iterasi terakhir sudah benar posisi
    for j in range(0, n-i-1):
        if data[j] > data[j+1]:
            # Tukar elemen jika urutan salah
            data[j], data[j+1] = data[j+1], data[j]
    print(f"Iterasi {i+1}: {data}")

print("Data setelah diurutkan:", data)

#Hasil Modifikasi
# Input array dari user
data_input = input("Masukkan elemen array yang akan diurutkan, pisahkan dengan spasi: ")
data = list(map(int, data_input.split()))

print("\nData awal:", data)

# Bubble Sort dengan detail pertukaran
n = len(data)
for i in range(n):
    swapped = False
    print(f"\nIterasi {i+1}:")
    for j in range(0, n-i-1):
        print(f"  Membandingkan {data[j]} dan {data[j+1]}")
        if data[j] > data[j+1]:
            data[j], data[j+1] = data[j+1], data[j]
            swapped = True
            print(f"  Ditukar → {data}")
    if not swapped:
        print("  Tidak ada pertukaran, array sudah terurut")
        break

print("\nData setelah diurutkan:", data)

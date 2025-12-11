# Membuat dictionary
buah = {
    "apel": 10,
    "mangga": 15,
    "jeruk": 12
}

# Menampilkan seluruh isi dictionary
print("Dictionary awal:", buah)

# Mengakses nilai berdasarkan key
print("Jumlah apel:", buah["apel"])

# Menambahkan item baru
buah["pisang"] = 20
print("Setelah menambahkan pisang:", buah)

# Mengubah nilai item
buah["mangga"] = 18
print("Setelah mengubah jumlah mangga:", buah)

# Menghapus item
del buah["jeruk"]
print("Setelah menghapus jeruk:", buah)

# Menampilkan semua key dan value
print("\nDaftar key:", list(buah.keys()))
print("Daftar value:", list(buah.values()))
print("Daftar item (key, value):", list(buah.items()))

#Hasil Modifikasi
# Membuat dictionary awal
buah = {
    "apel": 10,
    "mangga": 15,
    "jeruk": 12
}

# Fungsi menampilkan dictionary
def tampilkan_dict(d):
    if not d:
        print("Dictionary kosong!")
    else:
        print("\nIsi dictionary:")
        for key, value in d.items():
            print(f"{key}: {value}")

# Menu interaktif
while True:
    print("\n=== MENU DICTIONARY ===")
    print("1. Tampilkan dictionary")
    print("2. Tambah item")
    print("3. Ubah item")
    print("4. Hapus item")
    print("5. Keluar")
    
    pilihan = input("Pilih operasi (1-5): ")

    if pilihan == "1":
        tampilkan_dict(buah)
    elif pilihan == "2":
        key = input("Masukkan nama buah: ")
        value = int(input("Masukkan jumlah: "))
        buah[key] = value
        print(f"{key} berhasil ditambahkan/diupdate")
    elif pilihan == "3":
        key = input("Masukkan nama buah yang ingin diubah: ")
        if key in buah:
            value = int(input("Masukkan jumlah baru: "))
            buah[key] = value
            print(f"{key} berhasil diubah menjadi {value}")
        else:
            print(f"{key} tidak ditemukan!")
    elif pilihan == "4":
        key = input("Masukkan nama buah yang ingin dihapus: ")
        if key in buah:
            del buah[key]
            print(f"{key} berhasil dihapus")
        else:
            print(f"{key} tidak ditemukan!")
    elif pilihan == "5":
        print("Keluar dari program")
        break
    else:
        print("Pilihan tidak valid! Silakan coba lagi.")

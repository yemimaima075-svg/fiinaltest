# Membuat stack kosong
stack = []

# Fungsi push (menambahkan elemen)
def push(stack, data):
    stack.append(data)
    print(f"{data} ditambahkan ke stack")

# Fungsi pop (menghapus elemen terakhir)
def pop(stack):
    if len(stack) == 0:
        print("Stack kosong! Tidak ada elemen yang bisa dihapus")
        return None
    data = stack.pop()
    print(f"{data} dihapus dari stack")
    return data

# Fungsi peek (menampilkan elemen teratas)
def peek(stack):
    if len(stack) == 0:
        print("Stack kosong!")
        return None
    print(f"Elemen teratas: {stack[-1]}")
    return stack[-1]

# Fungsi tampilkan stack
def tampilkan(stack):
    print("Stack saat ini:", stack)

# Contoh penggunaan
push(stack, 10)
push(stack, 20)
push(stack, 30)

tampilkan(stack)

peek(stack)

pop(stack)
tampilkan(stack)

peek(stack)

#Hasil Modifikasi
# Membuat stack kosong
stack = []

# Fungsi push (menambahkan elemen)
def push(stack, data):
    stack.append(data)
    print(f"{data} ditambahkan ke stack")

# Fungsi pop (menghapus elemen terakhir)
def pop(stack):
    if len(stack) == 0:
        print("Stack kosong! Tidak ada elemen yang bisa dihapus")
        return None
    data = stack.pop()
    print(f"{data} dihapus dari stack")
    return data

# Fungsi peek (menampilkan elemen teratas)
def peek(stack):
    if len(stack) == 0:
        print("Stack kosong!")
        return None
    print(f"Elemen teratas: {stack[-1]}")
    return stack[-1]

# Fungsi tampilkan stack
def tampilkan(stack):
    if len(stack) == 0:
        print("Stack kosong!")
    else:
        print("Stack saat ini:", stack)

# Menu interaktif
while True:
    print("\n=== MENU STACK ===")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Tampilkan Stack")
    print("5. Keluar")

    pilihan = input("Pilih operasi (1-5): ")

    if pilihan == "1":
        data = int(input("Masukkan elemen yang akan di-push: "))
        push(stack, data)
    elif pilihan == "2":
        pop(stack)
    elif pilihan == "3":
        peek(stack)
    elif pilihan == "4":
        tampilkan(stack)
    elif pilihan == "5":
        print("Keluar dari program")
        break
    else:
        print("Pilihan tidak valid! Silakan coba lagi.")

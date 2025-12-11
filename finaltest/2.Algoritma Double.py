# Membuat class Node
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None  # pointer ke node sebelumnya
        self.next = None  # pointer ke node berikutnya

# Membuat class Doubly Linked List
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Menambahkan node di akhir
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        new_node.prev = current

    # Menambahkan node di awal
    def prepend(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    # Menghapus node dengan nilai tertentu
    def delete(self, data):
        current = self.head
        while current:
            if current.data == data:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev
                print(f"{data} dihapus dari list")
                return
            current = current.next
        print(f"{data} tidak ditemukan di list")

    # Menampilkan list dari awal ke akhir
    def tampilkan(self):
        current = self.head
        print("Doubly Linked List:", end=" ")
        while current:
            print(current.data, end=" <-> " if current.next else "")
            current = current.next
        print()

# Contoh penggunaan
dll = DoublyLinkedList()
dll.append(10)
dll.append(20)
dll.append(30)
dll.tampilkan()

dll.prepend(5)
dll.tampilkan()

dll.delete(20)
dll.tampilkan()

#hasil modifikasi
# Membuat class Node
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

# Membuat class Doubly Linked List
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Menambahkan node di akhir
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            print(f"{data} ditambahkan di akhir list")
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        new_node.prev = current
        print(f"{data} ditambahkan di akhir list")

    # Menambahkan node di awal
    def prepend(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            print(f"{data} ditambahkan di awal list")
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node
        print(f"{data} ditambahkan di awal list")

    # Menghapus node berdasarkan nilai
    def delete(self, data):
        current = self.head
        while current:
            if current.data == data:
                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next:
                    current.next.prev = current.prev
                print(f"{data} dihapus dari list")
                return
            current = current.next
        print(f"{data} tidak ditemukan di list")

    # Menampilkan list dari awal ke akhir
    def tampilkan_awal(self):
        current = self.head
        print("List dari awal ke akhir:", end=" ")
        while current:
            print(current.data, end=" <-> " if current.next else "")
            current = current.next
        print()

    # Menampilkan list dari akhir ke awal
    def tampilkan_akhir(self):
        current = self.head
        if not current:
            print("List kosong!")
            return
        while current.next:
            current = current.next
        print("List dari akhir ke awal:", end=" ")
        while current:
            print(current.data, end=" <-> " if current.prev else "")
            current = current.prev
        print()

# Menu interaktif
dll = DoublyLinkedList()

while True:
    print("\n=== MENU DOUBLY LINKED LIST ===")
    print("1. Tambah di awal (prepend)")
    print("2. Tambah di akhir (append)")
    print("3. Hapus data")
    print("4. Tampilkan list dari awal")
    print("5. Tampilkan list dari akhir")
    print("6. Keluar")

    pilihan = input("Pilih operasi (1-6): ")

    if pilihan == "1":
        data = int(input("Masukkan nilai yang akan ditambahkan di awal: "))
        dll.prepend(data)
    elif pilihan == "2":
        data = int(input("Masukkan nilai yang akan ditambahkan di akhir: "))
        dll.append(data)
    elif pilihan == "3":
        data = int(input("Masukkan nilai yang akan dihapus: "))
        dll.delete(data)
    elif pilihan == "4":
        dll.tampilkan_awal()
    elif pilihan == "5":
        dll.tampilkan_akhir()
    elif pilihan == "6":
        print("Keluar dari program")
        break
    else:
        print("Pilihan tidak valid! Silakan coba lagi.")

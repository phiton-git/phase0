class Inventory:

    def __init__(self):
        self.data = []

    def create(self):
        nama = input("Nama barang: ")
        kategori = input("Kategori: ")
        harga = int(input("Harga: "))

        barang = {
            "nama": nama,
            "kategori": kategori,
            "harga": harga
        }

        self.data.append(barang)
        print("Data berhasil ditambahkan")

    def read(self):
        if not self.data:
            print("Data belum ada")
            return

        for i, barang in enumerate(self.data, start=1):
            print(i, barang)

    def update(self):
        self.read()

        if not self.data:
            return

        nomor = int(input("Nomor barang: "))

        if 1 <= nomor <= len(self.data):
            barang = self.data[nomor - 1]

            barang["nama"] = input("Nama baru: ")
            barang["kategori"] = input("Kategori baru: ")
            barang["harga"] = int(input("Harga baru: "))

            print("Data berhasil diubah")
        else:
            print("Nomor tidak ditemukan")

    def delete(self):
        self.read()

        if not self.data:
            return

        nomor = int(input("Nomor barang: "))

        if 1 <= nomor <= len(self.data):
            self.data.pop(nomor - 1)
            print("Data berhasil dihapus")
        else:
            print("Nomor tidak ditemukan")


# Membuat object
app = Inventory()


while True:
    print("\\n=== INVENTORY OOP ===")
    print("1. Create")
    print("2. Read")
    print("3. Update")
    print("4. Delete")
    print("0. Exit")

    pilihan = input("Pilih: ")

    if pilihan == "1":
        app.create()
    elif pilihan == "2":
        app.read()
    elif pilihan == "3":
        app.update()
    elif pilihan == "4":
        app.delete()
    elif pilihan == "0":
        break
    else:
        print("Menu tidak tersedia")
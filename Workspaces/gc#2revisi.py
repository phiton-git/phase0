# 1. Mendefinisikan kelas Orang
class Orang:
    # Konstruktor untuk inisialisasi atribut (nama dan umur)
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    # Method perkenalan()
    def perkenalan(self):
        print(f"Halo Python, nama saya {self.nama} dan sekarang saya berusia {self.umur} tahun.")

# 2. Membuat objek statis dari kelas Orang
orang1 = Orang("Ani", 32)
orang2 = Orang("Budi", 42)

print(f"nama2 : {orang2.nama}")
print(f"umur2 : {orang2.umur}")

# 3. Membuat objek dinamis dari input user (Revisi Utama)
input_nama = input("Masukkan Nama Orang ke-3 : ")
input_umur = int(input("Masukkan Umur Orang ke-3 : "))
orang3 = Orang(input_nama, input_umur)

# 4. Mengakses atribut
print(f"{orang1.nama}")  # Output: Ani

# 5. Memanggil method objek
orang2.perkenalan()  # Output: Halo Python, nama saya Budi dan sekarang saya berusia 42 tahun.
orang3.perkenalan()  # Output: Halo Python, nama saya [Input User] dan sekarang saya berusia [Input User] tahun.

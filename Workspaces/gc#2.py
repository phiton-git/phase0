
# 1. Mendefisikan kelas Orang
class Orang:
    # Konstruktor untuk inisialisasi atribut (nama dan umur)
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    # Ini method perkenalan()
    def perkenalan(self):
        print(f"Halo Python, nama saya {self.nama} dan sekarang saya berusia {self.umur} tahun.")

#2. Membuat objek dari kelas Orang
orang1 = Orang("Ani",32)

orang2 = Orang("Budi",42)
print(f"nama2 : {orang2.nama}")
print(f"umur2 : {orang2.umur}")

orang3 = Orang("",0)
orang3.nama = input(f"Masukkan Nama Orang ke-3 : {orang3.nama}")
orang3.umur = int(input(f"Masukkan Umur Orang ke-3 : {orang3.umur}"))

#3. Mengakses atribut
print(f"{orang1.nama}")    # Output : Ani

#4. Memanggil method objek
orang2.perkenalan()     # Output : Halo Python, nama saya Budi dan sekarang saya berusia 42 tahun.
orang3.perkenalan()     # Input : Masukkan Nama Orang ke-3 : Cici
                        # Input : Masukkan Umur Orang ke-3 : 22
                        # Output : Halo Python, nama saya Cici dan sekarang saya berusia 22 tahun.

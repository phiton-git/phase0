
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

#3. Mengakses atribut
print(orang1.nama)    # Output : Ani
print(orang1.umur)    # Output : 32

#4. Memanggil method objek
orang2.perkenalan()     # Output : Halo Python, nama saya Budi dan sekarang saya berusia 42 tahun.

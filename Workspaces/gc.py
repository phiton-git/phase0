
class Task:
    def __init__(self,judul,deskripsi,status="Belum selesai"):
        self.judul = judul
        self.deskripsi = deskripsi
        self.status = status

class ToDoList:

    def __init__(self):
        self.tugas = []

    def buat_tugas(self):
        judul = input("Masukkan judul tugas : ")
        deskripsi = input("Masukkan deskripsi tugas :")

        task=Task(judul,deskripsi)
        self.tugas.append(task)
        print("Data berhasil diinput")

    def lihat_tugas(self):
        for x in self.tugas:
            print(f"{x.judul}-{x.deskripsi}-{x.status}")

    def ubah_tugas(self,judul):
        for x in self.tugas:
            if judul == x.judul:
                x.status = "Sudah selesai"

    def hapus_tugas(self,judul):
        urutan=0
        for x in self.tugas:
            if judul == x.judul:
                del self.tugas[urutan]
            else:
                urutan=urutan+1


    
daftar_tugas = ToDoList()

while True:
    print("ToDO List")
    print("0. Tutup")
    print("1. Buat Tugas")
    print("2. Tampilkan Tugas")
    print("3. Ubah Tugas")
    print("4. Hapus Tugas")

    pilihan = input ("Pilih angka 0-4 :")

    if pilihan == "1":
        daftar_tugas.buat_tugas()
    elif pilihan == "2":
        print("Lihat daftar tugas : ")
        daftar_tugas.lihat_tugas()
    elif pilihan == "3":
        pertanyaan=input("Masukkan judul yang mau diubah statusnya")
        daftar_tugas.ubah_tugas(pertanyaan)
    elif pilihan == "4":
        pertanyaan = input("Masukkan judul yang mau dihapus")
        daftar_tugas.hapus_tugas(pertanyaan)
        print(f"tugas {pertanyaan} berhasil dihapus")
    elif pilihan == "0":
        break
    else:
        print("Pilihan tidak tersedia")
    

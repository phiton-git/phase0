
class Task:
    def __init__(self,judul,deskripsi,status="BELUM SELESAI"):
        self.judul = judul
        self.deskripsi = deskripsi
        self.status = status

class ToDoList:

    def __init__(self):
        self.tugas = []

    # method membuat tugas
    def buat_tugas(self):
        judul = input("Masukkan judul tugas : ")
        deskripsi = input("Masukkan deskripsi tugas : ")

        task=Task(judul,deskripsi)
        self.tugas.append(task)
        print()
        print(f"=== OKE, tugas ({judul}) berhasil dibuat ===")

    # method melihat tugas
    def lihat_tugas(self):
        print()
        print(f"{"Judul" } ---- {"Deskripsi"} ---- {"Status"}")
        print("===============================================")
        for x in self.tugas:                   
            print(f"{x.judul} ---- {x.deskripsi} ---- {x.status}")    

    # method merubah tugas
    def ubah_tugas(self,judul):
        for x in self.tugas:
            if judul == x.judul:
                x.status = "SUDAH SELESAI"

    # method menghapus tugas
    def hapus_tugas(self,judul):
        urutan=0
        for x in self.tugas:
            if judul == x.judul:
                del self.tugas[urutan]
            else:
                urutan=urutan+1
    
    # method menjalankan tugas
    def jalankan(self):
        while True:
            print()
            print()
            print("=================")
            print("Program ToDO List")
            print("0. Tutup")
            print("1. Buat Tugas")
            print("2. Tampilkan Tugas")
            print("3. Ubah Tugas")
            print("4. Hapus Tugas")
            print()
            print()

            pilihan = input ("Pilih angka 0-4 : ")
            print("================")

            if pilihan == "1":
                daftar_tugas.buat_tugas()


            elif pilihan == "2":
                print("Lihat daftar tugas : ")
                daftar_tugas.lihat_tugas()


            elif pilihan == "3":
                print()                    
                print(f"{"JUDUL" } ---- {"DESKRIPSI"} ---- {"STATUS"}")
                print("===============================================")
                for x in self.tugas:                   
                    print(f"{x.judul} ---- {x.deskripsi} ---- {x.status}")    

                pertanyaan=input("Masukkan JUDUL yang mau diubah ( status = SUDAH SELESAI ) = ... ")
                daftar_tugas.ubah_tugas(pertanyaan)
                print(f"tugas {pertanyaan} sudah ditandai SUDAH SELESAI")


            elif pilihan == "4":

                print()                    
                print(f"{"JUDUL" } ---- {"DESKRIPSI"} ---- {"STATUS"}")
                print("===============================================")
                for x in self.tugas:                   
                    print(f"{x.judul} ---- {x.deskripsi} ---- {x.status}") 

                pertanyaan = input("Masukkan JUDUL yang mau dihapus ...")
                daftar_tugas.hapus_tugas(pertanyaan)
                print(f"tugas {pertanyaan} berhasil dihapus")


            elif pilihan == "0":
                print("program berhenti.")
                break
            else:
                print("Pilihan tidak tersedia")

    # if __name__ == "__main__":
    #     jalankan()

# pembuatan objek dari class  
daftar_tugas = ToDoList()

# memanggil method jalankan()
daftar_tugas.jalankan()



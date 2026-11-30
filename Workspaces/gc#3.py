# ==========================================
# A. MEMBUAT CLASS & METHOD (FUNCTION)
# ==========================================
class Orang:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    # Method menggunakan Python Function
    def perkenalan(self):
        print(f"\nHalo Python, nama saya {self.nama} dan sekarang saya berusia {self.umur} tahun.")
        
        # Menerapkan PYTHON CONDITIONAL (Percabangan)
        if self.umur < 18:
            print(f"Status Kategori: {self.nama} masih Kategori Anak-anak/Remaja.")
        elif self.umur <= 50:
            print(f"Status Kategori: {self.nama} masuk Kategori Dewasa Produktif.")
        else:
            print(f"Status Kategori: {self.nama} masuk Kategori Lansia.")

# ==========================================
# B. MENERAPKAN PYTHON LOOP (Perulangan)
# ==========================================
daftar_orang = [] # List penampung objek

print("=== PROGRAM INPUT DATA ORANG ===")
jumlah_data = int(input("Berapa data orang yang ingin dimasukkan? : "))

# Loop pertama: Mengambil input dinamis dan membuat Object
for i in range(jumlah_data):
    print(f"\n--- Menginput Data Orang ke-{i+1} ---")
    nama_input = input("Masukkan Nama : ")
    umur_input = int(input("Masukkan Umur : "))
    
    # Membuat objek baru menggunakan Class Orang
    objek_orang_baru = Orang(nama_input, umur_input)
    
    # Menyimpan objek ke dalam list
    daftar_orang.append(objek_orang_baru)

# ==========================================
# C. OUTPUT PROGRAM
# ==========================================
print("\n" + "="*30)
print("HASIL OUTPUT PERKENALAN OBJEK:")
print("="*30)

# Loop kedua: Menampilkan method dari setiap objek yang tersimpan
for orang in daftar_orang:
    orang.perkenalan()
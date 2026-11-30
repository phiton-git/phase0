jabatan = input('Jabatan: ')
jam_kerja = int(input('Jumlah jam kerja: '))

def hitung_penghasilan(jabatan,jam_kerja):

    if jabatan == "manager":
      upah_per_bulan = 10_000_000
    elif jabatan == "staff":
      upah_per_bulan = 6_000_000
    elif jabatan == "kasir":
      upah_per_bulan = 4_000_000

    upah_per_jam = 20_000
  


    # cek apakah jam kerja lebih dari 160 jam
    if jam_kerja > 160:
      tambahan_upah = jam_kerja * upah_per_jam
      total_upah = upah_per_bulan + tambahan_upah
    else:
      total_upah = upah_per_bulan

    print("Penghasilan : ",total_upah)


hitung_penghasilan(jabatan,jam_kerja)


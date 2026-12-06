# GC2#047 --- Fondasi Pandas: `describe()`, Unique, Frequency, Series, dan Boolean Indexing

**Nama:** Nawafi Suren\
**Batch:** HCK-047\
**Topik:** Data Exploration dengan Pandas\
**Tujuan:** Memahami cara membaca ringkasan statistik, distribusi
frekuensi, nilai unik, duplikasi, struktur Series, dan filtering.

------------------------------------------------------------------------

## 1. Mengapa Data Exploration penting?

Sebelum membersihkan atau menganalisis data, kita perlu mengetahui:

-   Berapa jumlah baris dan nilai yang tersedia?
-   Kolom bertipe apa?
-   Berapa banyak nilai yang berbeda?
-   Nilai apa yang paling sering muncul?
-   Apakah ada nilai kosong?
-   Apakah ada nilai yang berulang?

Prinsip penting:

> Jangan langsung mempercayai angka atau kesimpulan analisis. Periksa
> tipe data, proses yang menghasilkan angka, dan apakah kesimpulannya
> benar-benar didukung oleh data.

------------------------------------------------------------------------

## 2. `describe()` bergantung pada tipe data

Pandas memberikan ringkasan yang berbeda bergantung pada tipe data
kolom.

### 2.1 `describe()` pada kolom object

Contoh:

``` python
df[" Purchase_Amount "].describe()
```

Output pada dataset GC2#047:

``` text
count          946
unique         938
top       $178.04
freq             2
Name:  Purchase_Amount , dtype: object
```

Maknanya:

  Statistik         Nilai Arti
  ----------- ----------- ---------------------------------------------
  `count`             946 Jumlah nilai yang tidak kosong
  `unique`            938 Jumlah nilai berbeda
  `top`         `$178.04` Salah satu nilai dengan frekuensi tertinggi
  `freq`                2 Frekuensi nilai `top`
  `dtype`          object Kolom dibaca sebagai teks/object

Karena `Purchase_Amount` masih berupa teks yang mengandung simbol mata
uang `$`, Pandas belum memperlakukannya sebagai angka. Karena itu,
`describe()` tidak menampilkan `mean`, `std`, `min`, dan `max` numerik.

### 2.2 `describe()` pada kolom numerik

Contoh:

``` python
df["Age"].describe()
```

Ringkasan numerik biasanya berisi:

  Statistik   Arti
  ----------- ---------------------------
  `count`     Jumlah nilai tidak kosong
  `mean`      Rata-rata
  `std`       Standar deviasi
  `min`       Nilai terkecil
  `25%`       Kuartil pertama
  `50%`       Median / kuartil kedua
  `75%`       Kuartil ketiga
  `max`       Nilai terbesar

**Tidak perlu mengubah semua kolom numerik menjadi `object` hanya untuk
memperoleh `unique`, `top`, dan `freq`.** Gunakan `nunique()`,
`unique()`, dan `value_counts()` pada kolom numerik secara langsung jika
informasi tersebut dibutuhkan.

------------------------------------------------------------------------

## 3. Memahami `count`, `unique`, dan kemunculan tambahan

Pada kolom `Purchase_Amount`:

-   `count = 946`
-   `unique = 938`
-   `count - unique = 8`

Perhitungan:

``` python
count = 946
unique = 938

extra_occurrences = count - unique
print(extra_occurrences)  # 8
```

### Apa arti selisih 8?

Angka 8 adalah **jumlah kemunculan tambahan akibat pengulangan**, bukan
jumlah nilai berbeda yang duplikat.

Contoh sederhana:

``` python
data = ["A", "A", "A", "B", "B", "C", "D"]
```

Distribusinya:

  Nilai         Frekuensi   Kemunculan tambahan
  ----------- ----------- ---------------------
  A                     3                     2
  B                     2                     1
  C                     1                     0
  D                     1                     0
  **Total**         **7**                 **3**

-   `count = 7`: seluruh elemen.
-   `unique = 4`: nilai berbeda, yaitu A, B, C, D.
-   `count - unique = 3`: kemunculan tambahan akibat pengulangan.

Mengapa A menyumbang 2 tambahan? Satu kemunculan A menjadi representasi
nilai tersebut; dua kemunculan lainnya merupakan pengulangan. B
menyumbang satu tambahan.

Verifikasi dengan Pandas:

``` python
import pandas as pd

data = pd.Series(["A", "A", "A", "B", "B", "C", "D"])

print("Count :", data.count())
print("Unique:", data.nunique())
print("Extra :", data.count() - data.nunique())
```

Output:

``` text
Count : 7
Unique: 4
Extra : 3
```

### Dua ukuran duplikasi yang berbeda

1.  `count - unique`: jumlah total kemunculan tambahan.
2.  Jumlah nilai yang frekuensinya lebih dari satu: jumlah
    kategori/nilai berbeda yang mengalami pengulangan.

Keduanya bukan hal yang sama.

------------------------------------------------------------------------

## 4. `unique()`, `nunique()`, dan `value_counts()`

  -----------------------------------------------------------------------
  Fungsi                  Kegunaan                Contoh hasil
  ----------------------- ----------------------- -----------------------
  `unique()`              Menampilkan daftar      `['A', 'B', 'C']`
                          nilai berbeda           

  `nunique()`             Menghitung jumlah nilai `3`
                          berbeda                 

  `value_counts()`        Menghitung frekuensi    A: 3, B: 2, C: 1
                          setiap nilai            
  -----------------------------------------------------------------------

Contoh:

``` python
col = df[" Purchase_Amount "]

col.unique()       # Daftar nilai berbeda
col.nunique()      # Jumlah nilai berbeda
col.value_counts() # Frekuensi masing-masing nilai
```

Secara default, `nunique()` dan `count()` tidak menghitung nilai kosong
(`NaN`).

------------------------------------------------------------------------

## 5. Memahami `top`, `freq`, dan `max`

Ketiga istilah ini menjawab pertanyaan berbeda.

  -----------------------------------------------------------------------
  Istilah                             Makna
  ----------------------------------- -----------------------------------
  `top`                               Nilai yang memiliki frekuensi
                                      tertinggi (modus)

  `freq`                              Berapa kali nilai `top` muncul

  `max`                               Nilai terbesar menurut aturan
                                      perbandingan atau urutan tipe
                                      datanya
  -----------------------------------------------------------------------

Contoh:

``` python
data = pd.Series(["A", "B", "C", "A", "B", "A"])
```

Frekuensi:

  Nilai     Frekuensi
  ------- -----------
  A                 3
  B                 2
  C                 1

-   `top = A`, karena A paling sering muncul.
-   `freq = 3`, karena A muncul tiga kali.
-   `max()` pada string bukan mencari frekuensi; ia membandingkan nilai
    string menurut urutan leksikografis.

Untuk data numerik, `max()` mengembalikan angka terbesar. Untuk kolom
nominal/kategorikal, jangan menafsirkan `max()` sebagai kategori yang
paling populer.

**Penting:** Jika beberapa nilai sama-sama memiliki frekuensi tertinggi,
`describe()` hanya menampilkan satu `top` dan `freq`, bukan seluruh
nilai yang seri. Untuk melihat semua nilai yang seri, gunakan
`value_counts()`.

------------------------------------------------------------------------

## 6. Mengapa `value_counts()` menghasilkan urutan tertentu?

Contoh output GC2#047:

``` text
$178.04     2
$253.37     2
$365.88     2
$378.87     2
$430.75     2
$227.03     2
$490.41     2
$343.77     2
$197.90     1
$299.09     1
```

Secara default:

1.  `value_counts()` mengurutkan frekuensi dari terbesar ke terkecil.
2.  Jika frekuensi sama, urutan relatif nilai yang seri mengikuti urutan
    kemunculan pertama pada data sumber dalam perilaku default Pandas
    yang digunakan.

Karena itu, `$227.03` bisa tampil setelah `$430.75` walaupun nominalnya
lebih kecil. Pada kelompok frekuensi 2, hasil tersebut bukan urutan
nominal dari kecil ke besar.

Untuk membuat aturan pengurutan lebih eksplisit:

``` python
col.value_counts().sort_values(
    ascending=False,
    kind="stable"
)
```

Pilihan pengurutan:

``` python
col.value_counts()                  # Frekuensi terbesar ke terkecil
col.value_counts().sort_index()     # Urut berdasarkan label/index
col.value_counts().sort_values()    # Urut berdasarkan frekuensi
```

Catatan: `sort_index()` pada kolom `Purchase_Amount` yang masih berupa
string melakukan pengurutan leksikografis, bukan pengurutan numerik.
Untuk urutan nominal yang benar, bersihkan simbol `$` dan ubah ke tipe
numerik terlebih dahulu.

------------------------------------------------------------------------

## 7. Menemukan semua nilai dengan frekuensi tertinggi

Kode:

``` python
freq = df[" Purchase_Amount "].value_counts()

freq[freq == freq.max()]
```

Cara membacanya:

### Langkah 1 --- Simpan hasil frekuensi

``` python
freq = df[" Purchase_Amount "].value_counts()
```

`freq` adalah objek Pandas Series.

### Langkah 2 --- Cari frekuensi tertinggi

``` python
freq.max()
```

Pada hasil GC2#047, nilai tertingginya adalah `2`.

### Langkah 3 --- Bandingkan setiap frekuensi

``` python
freq == freq.max()
```

Hasilnya adalah Boolean Series, misalnya:

``` text
$178.04     True
$253.37     True
$365.88     True
$197.90    False
dtype: bool
```

### Langkah 4 --- Gunakan Boolean Series sebagai filter

``` python
freq[freq == freq.max()]
```

Secara konsep, ini seperti:

``` python
freq[[True, True, True, False]]
```

Pandas mengambil elemen yang posisinya bernilai `True`. Hasilnya tetap
Series dan mempertahankan index serta value asli.

Pada dataset ini, semua nilai yang muncul dua kali dan merupakan
frekuensi tertinggi akan ditampilkan.

------------------------------------------------------------------------

## 8. Mengapa hasil filter tetap berupa Series?

Pandas Series memiliki dua komponen penting:

-   **Index:** label untuk setiap elemen.
-   **Value:** isi/nilai pada elemen tersebut.

Pada hasil `value_counts()`:

  Index         Value
  ----------- -------
  `$178.04`         2
  `$253.37`         2
  `$365.88`         2

Dalam contoh ini:

-   Index adalah nilai `Purchase_Amount` (teks/object).
-   Value adalah jumlah kemunculan (integer).

Karena hasil filter masih berisi beberapa pasangan index-value, Pandas
mengembalikannya sebagai Series.

Periksa tipe data:

``` python
print(freq.index.dtype)
print(freq.dtype)
print(type(freq))
```

Secara umum, pada contoh ini hasilnya:

``` text
object
int64
<class 'pandas.core.series.Series'>
```

`dtype: int64` di bagian akhir output mengacu pada **value/frekuensi**,
bukan pada label `$178.04` di index.

------------------------------------------------------------------------

## 9. Boolean Indexing

Boolean Indexing adalah teknik memilih data berdasarkan kondisi yang
menghasilkan `True` atau `False`.

Contoh:

``` python
data = pd.Series([10, 20, 30, 20])

data > 15
```

Hasil kondisi:

``` text
0    False
1     True
2     True
3     True
dtype: bool
```

Gunakan kondisi tersebut sebagai filter:

``` python
data[data > 15]
```

Hasil:

``` text
1    20
2    30
3    20
dtype: int64
```

Perhatikan:

-   Hanya elemen dengan kondisi `True` yang dipilih.
-   Index asli (`1`, `2`, `3`) tetap dipertahankan.
-   Hasilnya tetap Series.

Bentuk umum:

``` python
series[kondisi_boolean]
```

Bukan berarti `series[True]`. Kondisinya adalah sekumpulan nilai Boolean
yang sejajar dengan elemen Series.

------------------------------------------------------------------------

## 10. Menghitung ringkasan secara manual dengan Pandas

Untuk kolom `Purchase_Amount`:

``` python
col = df[" Purchase_Amount "]

total = len(col)
count = col.count()
unique = col.nunique()
extra_occurrences = count - unique

print("Total              :", total)
print("Count               :", count)
print("Unique              :", unique)
print("Extra occurrences  :", extra_occurrences)
```

Hasil yang diperoleh dari dataset GC2#047:

``` text
Total              : 1000
Count               : 946
Unique              : 938
Extra occurrences  : 8
```

Keterangan:

-   `len(col)` menghitung jumlah seluruh baris, termasuk baris dengan
    nilai kosong.
-   `col.count()` menghitung nilai yang tidak kosong.
-   `col.nunique()` menghitung nilai berbeda, secara default mengabaikan
    `NaN`.
-   `count - unique` menghitung kemunculan tambahan akibat pengulangan
    di antara nilai yang tidak kosong.

### Menghitung jumlah nilai berbeda yang muncul lebih dari sekali

``` python
freq = col.value_counts()

duplicate_values = (freq > 1).sum()

print("Duplicate values:", duplicate_values)
```

### Menghitung total kemunculan tambahan

``` python
extra_occurrences = (freq - 1).clip(lower=0).sum()

print("Extra occurrences:", extra_occurrences)
```

Kedua ukuran tersebut menjawab pertanyaan berbeda:

-   `duplicate_values`: berapa banyak nilai berbeda yang muncul lebih
    dari sekali.
-   `extra_occurrences`: berapa banyak kemunculan tambahan setelah satu
    kemunculan pertama dari setiap nilai.

------------------------------------------------------------------------

## 11. Catatan nama kolom dan `KeyError`

Nama kolom asli pada dataset memiliki spasi di awal dan akhir:

``` python
" Purchase_Amount "
```

Karena itu, pemanggilan berikut dapat menghasilkan `KeyError` sebelum
nama kolom dibersihkan:

``` python
df["Purchase_Amount"]
```

Periksa nama kolom secara jelas:

``` python
for col in df.columns:
    print(repr(col))
```

`repr()` membantu memperlihatkan spasi yang sulit terlihat.

Untuk membersihkan spasi di awal dan akhir semua nama kolom:

``` python
df.columns = df.columns.str.strip()
```

Setelah itu, nama kolom dapat dipanggil sebagai:

``` python
df["Purchase_Amount"]
```

Perhatikan perbedaan:

``` python
df.column   # Bukan atribut standar daftar nama kolom
df.columns  # Atribut daftar nama kolom DataFrame
```

Gunakan `df.columns = ...` untuk benar-benar mengganti nama kolom
DataFrame.

------------------------------------------------------------------------

## 12. Hubungan konsep Pandas dengan SQL

Konsep `value_counts()` dapat dibandingkan dengan agregasi SQL.

Pandas:

``` python
df["Purchase_Channel"].value_counts()
```

SQL:

``` sql
SELECT
    Purchase_Channel,
    COUNT(*) AS frequency
FROM transactions
GROUP BY Purchase_Channel
ORDER BY frequency DESC;
```

Pemetaan konsep:

  -----------------------------------------------------------------------
  Pandas                              SQL
  ----------------------------------- -----------------------------------
  `value_counts()`                    `GROUP BY` + `COUNT(*)`

  `max()`                             `MAX()`

  `nunique()`                         `COUNT(DISTINCT kolom)`

  Boolean filtering                   `WHERE`

  Memilih frekuensi tertinggi         `ORDER BY frequency DESC` atau
                                      subquery/window function
  -----------------------------------------------------------------------

Pandas dan SQL memiliki konsep analisis yang saling berhubungan.
Memahami frekuensi dan filtering di Pandas akan membantu saat belajar
agregasi SQL.

------------------------------------------------------------------------

## 13. Ringkasan cepat

  -----------------------------------------------------------------------
  Pertanyaan                          Jawaban / fungsi
  ----------------------------------- -----------------------------------
  Berapa seluruh baris?               `len(col)`

  Berapa nilai tidak kosong?          `col.count()`

  Berapa nilai berbeda?               `col.nunique()`

  Apa saja nilai berbeda?             `col.unique()`

  Berapa frekuensi setiap nilai?      `col.value_counts()`

  Apa nilai dengan frekuensi          `col.describe()["top"]` untuk
  tertinggi?                          ringkasan object

  Berapa frekuensi nilai `top`?       `col.describe()["freq"]`

  Berapa nilai maksimum?              `col.max()`

  Berapa kemunculan tambahan?         `col.count() - col.nunique()`

  Berapa nilai berbeda yang berulang? `(col.value_counts() > 1).sum()`

  Bagaimana memilih baris berdasarkan `series[series > kondisi]`
  kondisi?                            
  -----------------------------------------------------------------------

## 14. Checkpoint pemahaman

Pastikan bisa menjelaskan dengan kata-kata sendiri:

1.  Apa perbedaan `count` dan `unique`?
2.  Mengapa `count - unique` bukan jumlah nilai berbeda yang duplikat?
3.  Apa perbedaan `top` dan `max`?
4.  Apa makna `freq`?
5.  Mengapa `value_counts()` mengurutkan berdasarkan frekuensi?
6.  Mengapa nilai dengan frekuensi seri bisa mengikuti urutan kemunculan
    pertama?
7.  Mengapa `freq[freq == freq.max()]` menghasilkan Series?
8.  Mengapa output Series dapat menampilkan index bertipe `object`
    tetapi value bertipe `int64`?
9.  Apa fungsi Boolean Indexing?
10. Mengapa `Purchase_Amount` perlu dibersihkan dan dikonversi sebelum
    analisis numerik?

------------------------------------------------------------------------

## Kesimpulan

Fondasi yang perlu diingat:

-   **Tipe data menentukan jenis ringkasan yang relevan.**
-   `describe()` adalah ringkasan, bukan distribusi lengkap.
-   `unique` menghitung nilai berbeda, bukan jumlah baris.
-   `top` adalah nilai dengan frekuensi tertinggi, bukan nilai terbesar.
-   `freq` adalah jumlah kemunculan nilai `top`.
-   `value_counts()` menampilkan distribusi frekuensi.
-   Boolean Indexing menyaring elemen berdasarkan kondisi.
-   Series memiliki index dan value.
-   Selalu periksa nama kolom dan tipe data sebelum melakukan analisis.

**Prinsip Data Engineer:** pahami struktur data, validasi asumsi, baru
lakukan transformasi dan analisis.

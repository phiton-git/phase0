# GC2#047 --- Rangkuman Data Exploration

**Konteks:** Graded Challenge 2 --- HCK-047\
**Dataset:** `consumer-behaviour.csv`\
**Tujuan:** Memahami struktur, karakteristik, distribusi, kualitas, dan
hubungan antarvariabel sebelum melakukan Data Cleaning dan normalisasi.

------------------------------------------------------------------------

## 1. Pengertian Data Exploration

Data Exploration adalah proses memeriksa dan memahami dataset sebelum
melakukan transformasi atau analisis lebih lanjut.

Tujuannya bukan hanya menjalankan fungsi Pandas, tetapi menghasilkan
tiga hal:

1.  **Observation** --- apa yang ditemukan?
2.  **Interpretation** --- apa arti temuan tersebut?
3.  **Action** --- apa tindakan yang perlu dilakukan?

Contoh:

-   Observation: `Purchase_Amount` terbaca sebagai `object` karena
    mengandung simbol `$`.
-   Interpretation: secara makna bisnis kolom ini adalah angka, tetapi
    belum bisa langsung dianalisis sebagai numerik.
-   Action: hilangkan simbol `$`, konversikan ke `float`, lalu periksa
    missing value dan distribusinya.

## 2. Peta besar Data Exploration

  -----------------------------------------------------------------------
  Bagian                  Fokus                   Fungsi/contoh utama
  ----------------------- ----------------------- -----------------------
  A. Structural           Bentuk dan struktur     `shape`, `columns`,
  Exploration             dataset                 `dtypes`, `info()`

  B. Statistical          Ringkasan statistik     `describe()`, `mean()`,
  Exploration             numerik                 `median()`, `std()`,
                                                  `quantile()`

  C. Distribution         Sebaran dan frekuensi   `value_counts()`,
  Exploration             nilai                   histogram, boxplot,
                                                  `skew()`

  D. Data Quality         Kelengkapan dan         `isnull()`,
  Exploration             validitas data          `duplicated()`,
                                                  pemeriksaan nilai tidak
                                                  valid

  E. Categorical          Kategori, frekuensi,    `unique()`,
  Exploration             proporsi, dan hubungan  `nunique()`,
                                                  `value_counts()`,
                                                  `mode()`, `crosstab()`

  F. Datetime / Temporal  Pola berdasarkan waktu  `to_datetime()`, `.dt`,
  Exploration                                     `groupby()`

  G. Relationship         Hubungan antarvariabel  `corr()`, `groupby()`,
  Exploration                                     `crosstab()`,
                                                  scatterplot
  -----------------------------------------------------------------------

Pembagian ini adalah kerangka kerja praktis. Beberapa bagian dapat
saling beririsan.

------------------------------------------------------------------------

## 3. A. Structural Exploration

**Pertanyaan:** Dataset ini memiliki ukuran, kolom, dan tipe data
seperti apa?

### 3.1 Dimensi dataset

``` python
df.shape
```

Dataset GC2 yang diperiksa memiliki bentuk `(1000, 26)`, yaitu 1.000
baris dan 26 kolom.

### 3.2 Nama kolom

``` python
df.columns.tolist()
```

Pada dataset GC2 terdapat nama kolom yang memiliki spasi di awal atau
akhir, misalnya `' Purchase_Amount '`.

Penanganan:

``` python
df.columns = df.columns.str.strip()
```

Setelah itu, akses kolom menggunakan nama yang sudah bersih:

``` python
df["Purchase_Amount"]
```

Perhatikan bahwa penulisan yang benar adalah `df.columns`, bukan
`df.column`.

### 3.3 Tipe data

``` python
df.dtypes
df.info()
```

  dtype              Contoh                 Makna umum
  ------------------ ---------------------- ---------------------------
  `int64`            `25`                   Bilangan bulat
  `float64`          `25.5`                 Bilangan desimal
  `object`           `"Female"`             Umumnya teks/objek Python
  `string`           `"Jakarta"`            Teks
  `bool`             `True`, `False`        Boolean
  `datetime64[ns]`   `2024-03-01`           Tanggal/waktu
  `category`         `Low`, `Mid`, `High`   Kategori

**Penting:** dtype teknis berbeda dari makna data. `Gender` dapat
bertipe `object` tetapi secara analisis adalah categorical.
`Purchase_Amount` dapat bertipe `object` karena simbol mata uang.
Tanggal juga bisa masih `object` sebelum dikonversi.

Jangan mengubah dtype secara membabi buta. Pahami makna kolom dan aturan
bisnis terlebih dahulu.

------------------------------------------------------------------------

## 4. B. Statistical Exploration

**Pertanyaan:** Bagaimana karakteristik statistik variabel numerik?

Contoh kolom GC2 yang numerik atau bermakna numerik: `Age`,
`Frequency_of_Purchase`, `Customer_Satisfaction`, `Time_to_Decision`.
`Purchase_Amount` juga bermakna numerik, tetapi perlu dibersihkan dari
simbol mata uang terlebih dahulu.

### 4.1 Statistik deskriptif

``` python
df.describe()
df["Age"].describe()
```

  Statistik   Makna
  ----------- ----------------------------------------
  `count`     Jumlah nilai yang tidak missing
  `mean`      Rata-rata
  `std`       Standar deviasi atau ukuran penyebaran
  `min`       Nilai terkecil
  `25%`       Kuartil pertama
  `50%`       Median
  `75%`       Kuartil ketiga
  `max`       Nilai terbesar

Jika kolom masih `object`, `describe()` menampilkan ringkasan
kategorikal, bukan statistik numerik. Untuk `Purchase_Amount` mentah,
misalnya, hasil dapat berisi `count`, `unique`, `top`, dan `freq`, bukan
`mean`.

### 4.2 Mean dan median

``` python
df["Age"].mean()
df["Age"].median()
```

-   Mean jauh di atas median dapat mengindikasikan ekor kanan atau nilai
    besar yang memengaruhi rata-rata.
-   Mean jauh di bawah median dapat mengindikasikan ekor kiri atau nilai
    kecil yang memengaruhi rata-rata.
-   Mean dan median berdekatan dapat mengindikasikan distribusi relatif
    simetris.

Perbedaan mean dan median bukan bukti tunggal adanya outlier.

### 4.3 Standar deviasi dan quantile

``` python
df["Age"].std()

df["Age"].quantile([0.25, 0.50, 0.75, 0.90, 0.95])
```

Std mengukur penyebaran data terhadap rata-rata. Quantile menunjukkan
posisi nilai pada persentase distribusi tertentu.

### 4.4 Pemeriksaan nilai tidak masuk akal

``` python
df["Age"].min()
df["Age"].max()
```

Jika ada nilai yang tidak masuk akal, periksa record dan aturan bisnis.
Jangan langsung menghapusnya. Koreksi hanya jika sumber nilai yang benar
tersedia; jika tidak, tandai dan investigasi.

------------------------------------------------------------------------

## 5. C. Distribution Exploration

**Pertanyaan:** Bagaimana nilai tersebar dan seberapa sering nilai
muncul?

### 5.1 Frekuensi

``` python
df["Age"].value_counts()
df["Age"].value_counts(normalize=True) * 100
```

`value_counts()` menghitung frekuensi. `normalize=True` menghasilkan
proporsi.

### 5.2 Histogram

``` python
import matplotlib.pyplot as plt

df["Age"].hist(bins=20)
plt.title("Distribution of Customer Age")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()
```

Histogram membantu melihat bentuk distribusi:

-   Symmetric: relatif seimbang.
-   Right-skewed: ekor lebih panjang ke kanan.
-   Left-skewed: ekor lebih panjang ke kiri.
-   Multimodal: terdapat beberapa puncak.

### 5.3 Boxplot dan IQR

``` python
df.boxplot(column="Age")
plt.show()
```

Boxplot menunjukkan median, kuartil, IQR, whisker, dan titik yang
berpotensi outlier.

Rumus:

``` text
IQR = Q3 - Q1
Lower = Q1 - 1.5 * IQR
Upper = Q3 + 1.5 * IQR
```

Kode:

``` python
q1 = df["Age"].quantile(0.25)
q3 = df["Age"].quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = df[
    (df["Age"] < lower) |
    (df["Age"] > upper)
]
```

Outlier tidak otomatis berarti data salah. Nilai ekstrem dapat valid dan
penting secara bisnis. Tindakan dapat berupa koreksi, mempertahankan,
transformasi, metode robust, atau investigasi.

### 5.4 Skewness

``` python
df["Age"].skew()
```

-   Mendekati 0: relatif simetris.
-   Positif: cenderung right-skewed.
-   Negatif: cenderung left-skewed.

Skewness bukan satu-satunya dasar untuk melakukan transformasi.

------------------------------------------------------------------------

## 6. D. Data Quality Exploration

**Pertanyaan:** Apakah data lengkap, unik, konsisten, dan valid?

### 6.1 Missing values

``` python
df.isnull().sum()
```

Persentase missing:

``` python
missing_pct = df.isnull().sum() / len(df) * 100
missing_pct.sort_values(ascending=False)
```

Pilihan penanganan bergantung pada makna kolom dan aturan bisnis:

-   Numerik: mean, median, nilai default, atau aturan bisnis.
-   Kategorikal: kategori `Unknown`, imputasi, atau drop.
-   Missing sangat sedikit: drop baris mungkin dapat dipertimbangkan.
-   Missing sangat banyak: evaluasi kegunaan kolom.

**Untuk GC2, ikuti instruksi assignment:** `Purchase_Amount`,
`Customer_Satisfaction`, `Time_to_Decision`, dan `Frequency_of_Purchase`
diisi nol; kolom lain mengikuti ketentuan drop baris yang memiliki
missing value.

### 6.2 Duplicate records

``` python
df.duplicated().sum()
df[df.duplicated()]
```

Duplikat berdasarkan kolom tertentu:

``` python
df.duplicated(subset=["Gender", "Age"]).sum()
```

Dua orang dengan gender dan usia sama belum tentu record duplikat.
Definisikan kunci atau identitas record berdasarkan konteks bisnis
sebelum menghapus.

Jika sudah dipastikan duplikat:

``` python
df = df.drop_duplicates()
```

### 6.3 Invalid values dan konsistensi

``` python
df["Gender"].value_counts(dropna=False)
```

Periksa variasi seperti `Male`, `male`, `Female`, `female`, atau
kategori tidak dikenal. Normalisasi hanya jika variasi tersebut memang
memiliki makna yang sama.

Contoh validasi skor kepuasan jika aturan bisnis menetapkan rentang
1--10:

``` python
invalid = df[
    (df["Customer_Satisfaction"] < 1) |
    (df["Customer_Satisfaction"] > 10)
]
```

Jangan mengasumsikan rentang bisnis tanpa memeriksa definisi dataset.

------------------------------------------------------------------------

## 7. E. Categorical Exploration

**Pertanyaan:** Kategori apa saja yang tersedia, berapa frekuensinya,
bagaimana proporsinya, dan bagaimana hubungannya dengan variabel lain?

Contoh kolom categorical pada GC2:

  Kolom                    Jenis kategori
  ------------------------ ----------------
  `Gender`                 Nominal
  `Income_Level`           Ordinal
  `Marital_Status`         Nominal
  `Education_Level`        Ordinal
  `Occupation`             Nominal
  `Purchase_Category`      Nominal
  `Purchase_Channel`       Nominal
  `Discount_Sensitivity`   Ordinal
  `Payment_Method`         Nominal
  `Purchase_Intent`        Nominal
  `Shipping_Preference`    Nominal

Daftar ini merupakan klasifikasi berdasarkan makna kolom; pastikan
definisi dan urutannya sesuai data sebenarnya.

### 7.1 Identifikasi kategori --- `unique()`

``` python
df["Gender"].unique()
```

Untuk kolom object:

``` python
categorical_cols = df.select_dtypes(include="object").columns

for col in categorical_cols:
    print(f"\nKolom: {col}")
    print(df[col].unique())
```

Tujuan: melihat kategori yang tersedia, variasi penulisan, kategori
tidak dikenal, dan kemungkinan inkonsistensi.

Kode tersebut hanya mengambil dtype `object`; kolom `category` atau
`string` perlu dipertimbangkan terpisah. Kolom numerik yang secara makna
kategorikal juga mungkin perlu ditentukan manual.

### 7.2 Jumlah kategori unik --- `nunique()`

``` python
df["Gender"].nunique()

for col in categorical_cols:
    print(col, df[col].nunique())
```

Jumlah kategori unik disebut cardinality:

-   Rendah: sedikit kategori, misalnya Gender.
-   Sedang: beberapa kategori, misalnya Education Level.
-   Tinggi: banyak kategori, misalnya nama produk atau kota.

High cardinality perlu diperiksa karena dapat mengandung variasi
penulisan atau kategori yang sangat jarang.

### 7.3 Frequency Analysis --- `value_counts()`

``` python
df["Gender"].value_counts()
```

Untuk semua kolom:

``` python
for col in categorical_cols:
    print(f"\n{col}")
    print(df[col].value_counts(dropna=False))
```

Frequency adalah jumlah kemunculan setiap kategori. `dropna=False`
membuat missing value ikut terlihat.

### 7.4 Proportion Analysis

``` python
df["Gender"].value_counts(normalize=True)
```

Dalam persen:

``` python
(df["Gender"].value_counts(normalize=True) * 100).round(2)
```

Frequency menjawab "berapa jumlahnya?", sedangkan proportion menjawab
"berapa bagian dari keseluruhan?".

### 7.5 Mode --- kategori paling sering

``` python
df["Gender"].mode()
df["Gender"].value_counts().idxmax()
```

`mode()` mengembalikan kategori dengan frekuensi tertinggi dan dapat
menghasilkan lebih dari satu nilai jika terjadi seri. `idxmax()`
mengembalikan kategori pada frekuensi maksimum.

### 7.6 Rare Category --- kategori jarang

``` python
freq = df["Purchase_Category"].value_counts()
rare_categories = freq[freq < 5]
rare_categories
```

Investigasi apakah kategori jarang tersebut valid, salah ketik, atau
memang segmen bisnis kecil. Jangan otomatis menggabungkannya karena
kategori langka bisa tetap penting.

### 7.7 Visualisasi kategori

Bar chart:

``` python
df["Purchase_Channel"].value_counts().plot(kind="bar")

plt.title("Purchase Channel Frequency")
plt.xlabel("Purchase Channel")
plt.ylabel("Frequency")
plt.xticks(rotation=45)
plt.show()
```

Proporsi:

``` python
df["Purchase_Channel"].value_counts(normalize=True).plot(kind="bar")
plt.title("Purchase Channel Proportion")
plt.ylabel("Proportion")
plt.show()
```

Pilihan visualisasi:

  Visualisasi      Kegunaan
  ---------------- -------------------------------------------
  Bar chart        Membandingkan frekuensi kategori
  Percentage bar   Membandingkan proporsi
  Pie chart        Komposisi dengan kategori sedikit
  Stacked bar      Membandingkan komposisi beberapa kelompok

### 7.8 Cross-tabulation --- hubungan kategori dengan kategori

``` python
import pandas as pd

pd.crosstab(
    df["Gender"],
    df["Purchase_Channel"]
)
```

Proporsi per baris:

``` python
pd.crosstab(
    df["Gender"],
    df["Purchase_Channel"],
    normalize="index"
).round(2)
```

Crosstab membantu menjawab apakah distribusi `Purchase_Channel` berbeda
di antara kelompok Gender.

### 7.9 Categorical vs Numeric --- kategori dengan angka

Setelah `Purchase_Amount` dikonversi menjadi numerik:

``` python
df.groupby("Gender")["Purchase_Amount"].agg(
    ["count", "mean", "median", "sum"]
)
```

Contoh lain:

``` python
df.groupby("Purchase_Channel")["Purchase_Amount"].agg(
    ["count", "mean", "median", "sum"]
)
```

Makna:

-   `count`: jumlah record yang masuk perhitungan.
-   `mean`: rata-rata nominal.
-   `median`: nilai tengah.
-   `sum`: total nominal dari record.

`sum` bukan otomatis jumlah pelanggan unik atau pendapatan bisnis yang
tervalidasi. Pastikan definisi transaksi dan metrik bisnisnya benar.

### 7.10 Nominal vs Ordinal

**Nominal:** kategori tidak memiliki tingkatan. Contoh: Gender, Marital
Status, Payment Method, Purchase Channel.

**Ordinal:** kategori memiliki urutan. Contoh potensial: Income Level,
Education Level, Discount Sensitivity. Urutan harus ditentukan
berdasarkan definisi bisnis, bukan urutan alfabet.

Contoh:

``` python
income_order = ["Low", "Middle", "High"]

df["Income_Level"] = pd.Categorical(
    df["Income_Level"],
    categories=income_order,
    ordered=True
)
```

Gunakan ordinal hanya jika urutannya memang benar dan didukung definisi
data.

### 7.11 Keputusan berdasarkan temuan categorical

  -----------------------------------------------------------------------
  Temuan                              Tindakan potensial
  ----------------------------------- -----------------------------------
  Penulisan tidak konsisten           Normalisasi jika maknanya sama

  Kategori tidak dikenal              Investigasi dan standarkan bila
                                      perlu

  Kategori jarang                     Periksa validitas; pertahankan atau
                                      gabungkan berdasarkan konteks

  Missing category                    Imputasi, drop, atau pertahankan
                                      sebagai missing sesuai aturan

  Banyak kategori unik                Evaluasi standardisasi dan strategi
                                      encoding

  Kategori ordinal                    Tentukan urutan yang benar

  Distribusi tidak seimbang           Laporkan proporsi dan evaluasi
                                      dampaknya

  Perbedaan nilai numerik antar       Analisis dengan `groupby()`
  kategori                            
  -----------------------------------------------------------------------

**Kesimpulan categorical:** jangan berhenti pada `unique()` dan
`value_counts()`. Analisis kategori, jumlah, proporsi, mode, kategori
langka, urutan, visualisasi, serta hubungannya dengan variabel lain.

------------------------------------------------------------------------

## 8. F. Datetime / Temporal Exploration

**Pertanyaan:** Kapan record terjadi dan apakah terdapat pola
berdasarkan waktu?

Kolom GC2: `Time_of_Purchase`.

### 8.1 Konversi datetime

``` python
df["Time_of_Purchase"] = pd.to_datetime(
    df["Time_of_Purchase"],
    errors="coerce"
)
```

`errors="coerce"` mengubah tanggal yang gagal dibaca menjadi `NaT`.

### 8.2 Rentang waktu

``` python
df["Time_of_Purchase"].min()
df["Time_of_Purchase"].max()
```

### 8.3 Ekstraksi komponen tanggal

``` python
df["Year"] = df["Time_of_Purchase"].dt.year
df["Month"] = df["Time_of_Purchase"].dt.month
df["Day"] = df["Time_of_Purchase"].dt.day
df["Day_Name"] = df["Time_of_Purchase"].dt.day_name()
```

### 8.4 Analisis per bulan

Setelah `Purchase_Amount` menjadi numerik:

``` python
df.groupby("Month")["Purchase_Amount"].sum()
```

Visualisasi tren:

``` python
df.groupby("Month")["Purchase_Amount"].sum().plot(
    kind="line",
    marker="o"
)

plt.title("Monthly Purchase Amount")
plt.xlabel("Month")
plt.ylabel("Total Purchase Amount")
plt.show()
```

Pertanyaan: bulan apa yang memiliki total pembelian tertinggi? Apakah
ada kenaikan atau penurunan? Apakah terdapat pola musiman?

Jika data hanya mencakup satu tahun, jangan langsung menyimpulkan
seasonality tahunan yang berulang.

### 8.5 Penanganan masalah datetime

  Temuan                              Tindakan
  ----------------------------------- -------------------------------
  Format tanggal tidak konsisten      Periksa format sumber
  Gagal dikonversi menjadi datetime   Investigasi nilai `NaT`
  Tanggal di luar periode bisnis      Validasi sumber
  Tanggal kosong                      Terapkan aturan missing value

------------------------------------------------------------------------

## 9. G. Relationship Exploration

**Pertanyaan:** Apakah suatu variabel memiliki hubungan dengan variabel
lain?

### 9.1 Correlation

``` python
numeric_df = df.select_dtypes(include="number")
numeric_df.corr()
```

Korelasi Pearson berada pada rentang -1 sampai +1:

-   Mendekati +1: hubungan linear positif kuat.
-   Mendekati 0: hubungan linear lemah.
-   Mendekati -1: hubungan linear negatif kuat.

Visualisasi:

``` python
import seaborn as sns

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm"
)
plt.show()
```

Korelasi tidak membuktikan sebab-akibat. Pearson mengukur hubungan
linear, bukan seluruh bentuk hubungan.

### 9.2 Groupby

``` python
df.groupby("Purchase_Channel")["Purchase_Amount"].mean()
```

Gunakan untuk membandingkan metrik numerik antar kelompok kategori.
Periksa juga jumlah record dan variasinya.

### 9.3 Crosstab

``` python
pd.crosstab(
    df["Purchase_Intent"],
    df["Purchase_Channel"]
)
```

Gunakan untuk membandingkan distribusi dua variabel kategorikal.

### 9.4 Scatterplot

``` python
sns.scatterplot(
    data=df,
    x="Age",
    y="Purchase_Amount"
)
plt.title("Age vs Purchase Amount")
plt.show()
```

Gunakan untuk mencari pola hubungan dua variabel numerik dan melihat
titik ekstrem.

### 9.5 Interpretasi bisnis

Contoh pertanyaan:

-   Apakah rata-rata pembelian berbeda berdasarkan Purchase Channel?
-   Apakah Customer Satisfaction berbeda berdasarkan Purchase Intent?
-   Apakah Age memiliki hubungan dengan Purchase Amount?
-   Apakah pola Purchase Channel berbeda menurut Gender?

Jangan menyimpulkan sebab-akibat hanya dari perbedaan rata-rata,
korelasi, atau pola visual.

------------------------------------------------------------------------

## 10. Ringkasan fungsi Pandas

  Exploration    Fungsi             Tujuan
  -------------- ------------------ -----------------------------
  Structural     `shape`            Dimensi dataset
  Structural     `columns`          Nama kolom
  Structural     `dtypes`           Tipe data
  Structural     `info()`           Ringkasan struktur
  Statistical    `describe()`       Statistik deskriptif
  Statistical    `mean()`           Rata-rata
  Statistical    `median()`         Median
  Statistical    `std()`            Penyebaran
  Statistical    `quantile()`       Kuantil
  Distribution   `value_counts()`   Frekuensi
  Distribution   `hist()`           Distribusi numerik
  Distribution   `boxplot()`        Sebaran dan potensi outlier
  Distribution   `skew()`           Kemencengan distribusi
  Quality        `isnull()`         Missing values
  Quality        `duplicated()`     Duplikasi
  Quality        `nunique()`        Jumlah kategori unik
  Categorical    `unique()`         Daftar kategori
  Categorical    `mode()`           Kategori paling sering
  Categorical    `crosstab()`       Hubungan kategori
  Datetime       `to_datetime()`    Konversi tanggal
  Datetime       `.dt`              Ekstraksi komponen waktu
  Relationship   `corr()`           Korelasi numerik
  Relationship   `groupby()`        Perbandingan kelompok
  Relationship   `scatterplot()`    Hubungan dua numerik

------------------------------------------------------------------------

## 11. Urutan pengerjaan Data Exploration untuk GC2#047

1.  **Load Dataset:** `read_csv()`, `head()`, `tail()`.
2.  **Structural Exploration:** `shape`, `columns`, `dtypes`, `info()`.
3.  **Statistical Exploration:** `describe()`, `mean()`, `median()`,
    `std()`.
4.  **Distribution Exploration:** `value_counts()`, histogram, boxplot,
    skewness.
5.  **Data Quality Exploration:** missing, duplicate, invalid,
    consistency.
6.  **Categorical Exploration:** unique, frequency, proportion, rare
    category, crosstab, groupby.
7.  **Datetime Exploration:** konversi tanggal, rentang waktu, analisis
    temporal.
8.  **Relationship Exploration:** correlation, groupby, crosstab,
    scatterplot.
9.  **Exploration Findings:** tulis temuan, interpretasi, dan keputusan
    sebelum cleaning.

------------------------------------------------------------------------

## 12. Standar dokumentasi hasil exploration

Untuk setiap temuan, tulis tiga unsur:

### Observation

Apa yang ditemukan dari data?

### Interpretation

Apa arti temuan tersebut dalam konteks data atau bisnis?

### Action

Apa tindakan berikutnya dan mengapa?

Contoh:

  -----------------------------------------------------------------------
  Unsur                               Isi
  ----------------------------------- -----------------------------------
  Observation                         `Purchase_Amount` terbaca sebagai
                                      object karena mengandung `$`

  Interpretation                      Kolom secara bisnis adalah angka,
                                      tetapi dtype belum mendukung
                                      operasi numerik langsung

  Action                              Hilangkan simbol `$`, konversi ke
                                      float, lalu periksa missing value
                                      dan distribusi
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 13. Checkpoint --- Categorical Exploration

1.  Apa perbedaan `unique()` dan `value_counts()`?
    -   `unique()` menampilkan kategori unik.
    -   `value_counts()` menghitung frekuensi tiap kategori.
2.  Apa perbedaan frequency dan proportion?
    -   Frequency adalah jumlah kemunculan.
    -   Proportion adalah bagian/rasio dari total.
3.  `Gender` termasuk categorical jenis apa?
    -   Nominal, karena tidak memiliki tingkatan.
4.  Jika ingin menghitung rata-rata `Purchase_Amount` untuk setiap
    `Purchase_Channel`, gunakan:
    -   `groupby()` lalu `mean()` atau `agg()`.

------------------------------------------------------------------------

## 14. Prinsip utama

Data Exploration bukan kegiatan menjalankan sebanyak mungkin fungsi
Pandas. Tujuannya adalah mengubah data mentah menjadi pemahaman yang
dapat dipertanggungjawabkan.

**Alur berpikir:**

`Inspect → Understand → Validate → Interpret → Decide → Clean`

Untuk GC2#047, selesaikan eksplorasi dan dokumentasikan temuan sebelum
masuk ke Data Cleaning. Tetap ikuti instruksi assignment ketika
menentukan tindakan cleaning; hasil eksplorasi tidak boleh menggantikan
aturan resmi tugas.

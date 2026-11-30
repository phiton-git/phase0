# W3D2AM -- API (FastAPI)

## Hacktiv8 Data Science Fulltime Program -- Phase 0, Week 3

Materi ini membahas cara membuat API menggunakan Python dan FastAPI,
mengambil data dari CSV, menyediakan endpoint untuk mengakses data,
menangani error, menggunakan API Key, serta melakukan deployment API ke
internet.

------------------------------------------------------------------------

## 1. Apa Itu API?

**API (Application Programming Interface)** adalah jembatan komunikasi
antara dua aplikasi agar keduanya dapat saling bertukar data.

Contoh sederhana:

-   Aplikasi A menyimpan data karyawan.
-   Aplikasi B membutuhkan data karyawan tersebut.
-   API menjadi perantara agar Aplikasi B bisa meminta data dari
    Aplikasi A.

Dalam materi ini, API mengambil data karyawan dari file CSV.

### Alur kerja API

1.  `mock-employees.csv` menyimpan data karyawan.
2.  Pandas membaca dan mengolah data CSV.
3.  FastAPI menerima request dari pengguna.
4.  API mengirim response dalam format JSON.

------------------------------------------------------------------------

## 2. Library yang Digunakan

``` python
from fastapi import FastAPI, HTTPException
import pandas as pd
```

  Library           Fungsi
  ----------------- -------------------------------
  `FastAPI`         Membuat aplikasi API
  `HTTPException`   Menangani error HTTP
  `pandas`          Membaca dan mengolah data CSV

Contoh membaca CSV:

``` python
df = pd.read_csv("mock-employees.csv")
```

Perintah tersebut membaca file CSV dan menyimpannya sebagai DataFrame.

------------------------------------------------------------------------

## 3. Membuat Aplikasi FastAPI

``` python
app = FastAPI()
```

Penjelasan:

-   `app` adalah nama variabel yang menyimpan objek aplikasi.
-   `FastAPI()` membuat instance aplikasi FastAPI.
-   Endpoint akan didaftarkan ke objek `app`.

`app` dapat dibayangkan sebagai wadah utama aplikasi API.

------------------------------------------------------------------------

## 4. Memahami Endpoint

**Endpoint** adalah alamat URL yang digunakan pengguna untuk meminta
data dari API.

Pada contoh materi terdapat tiga endpoint.

### 4.1 Endpoint halaman utama `/`

``` python
@app.get("/")
def handleGetData():
    return {
        "message": "hello!"
    }
```

Penjelasan:

-   `@app.get("/")` adalah decorator yang mendaftarkan endpoint HTTP GET
    pada URL utama.
-   `handleGetData()` adalah fungsi yang dijalankan ketika endpoint
    dipanggil.
-   `return` mengembalikan response.

Contoh response JSON:

``` json
{
    "message": "hello!"
}
```

Nama fungsi bebas, tetapi sebaiknya menggambarkan tugas fungsi tersebut.

### 4.2 Endpoint mengambil seluruh data `/data`

``` python
@app.get("/data")
def handleCSV():

    # 1. Membaca CSV
    df = pd.read_csv("mock-employees.csv")

    # 2. Mengubah DataFrame menjadi list of dictionaries
    df = df.to_dict(orient="records")

    # 3. Mengembalikan data
    return {
        "data": df
    }
```

Misalnya isi CSV:

    id name    department      salary
  ---- ------- ------------ ---------
     1 Andi    IT             8000000
     2 Budi    HR             6000000
     3 Citra   Finance        7500000

#### Memahami `to_dict(orient="records")`

``` python
df.to_dict(orient="records")
```

Perintah tersebut mengubah setiap baris DataFrame menjadi dictionary,
lalu mengumpulkannya dalam sebuah list.

Contoh hasil:

``` python
[
    {"id": 1, "name": "Andi", "department": "IT"},
    {"id": 2, "name": "Budi", "department": "HR"}
]
```

Beberapa pilihan `orient`:

  Orient      Bentuk hasil
  ----------- ---------------------------------
  `records`   Setiap baris menjadi dictionary
  `list`      Setiap kolom menjadi list
  `dict`      Dictionary berdasarkan kolom
  `index`     Dictionary berdasarkan index

Untuk mengirim kumpulan record melalui API, `records` biasanya praktis
digunakan.

### 4.3 Endpoint mengambil data berdasarkan ID `/data/{id}`

``` python
@app.get("/data/{id}")
def handleFilter(id: int):

    # 1. Membaca CSV
    df = pd.read_csv("mock-employees.csv")

    # 2. Filter berdasarkan ID
    df = df[df["id"] == id]

    # 3. Error handling
    if df.empty:
        raise HTTPException(
            status_code=404,
            detail="data tidak ditemukan!"
        )

    # 4. Mengubah DataFrame menjadi list of dictionaries
    df = df.to_dict(orient="records")

    # 5. Mengembalikan data
    return {"data": df}
```

#### A. Path parameter

``` python
@app.get("/data/{id}")
```

`{id}` merupakan **path parameter**, yaitu parameter dinamis yang
diambil dari URL.

Contoh:

-   `/data/1`
-   `/data/2`
-   `/data/100`

Nilai ID berubah mengikuti URL yang diminta.

#### B. Type hint

``` python
def handleFilter(id: int):
```

`id: int` memberi tahu FastAPI bahwa parameter `id` harus berupa
integer.

Contoh:

-   `/data/1` → valid.
-   `/data/2` → valid.
-   `/data/abc` → tidak valid dan umumnya menghasilkan HTTP 422.

#### C. Boolean indexing

``` python
df = df[df["id"] == id]
```

Ini adalah teknik filtering Pandas.

Contoh:

``` python
df = df[df["id"] == 2]
```

Hasilnya hanya baris yang memiliki nilai ID sama dengan 2.

#### D. Error handling dengan `HTTPException`

``` python
if df.empty:
    raise HTTPException(
        status_code=404,
        detail="data tidak ditemukan!"
    )
```

Misalnya pengguna mengakses `/data/100`, tetapi ID 100 tidak ada di CSV.

Tanpa pemeriksaan, fungsi dapat mengembalikan list kosong dengan status
HTTP 200. Dengan `HTTPException`, API mengembalikan status 404.

`df.empty` bernilai `True` jika DataFrame tidak memiliki baris.

Perbedaan perintah:

  Perintah   Fungsi
  ---------- ----------------------------------
  `return`   Mengembalikan hasil fungsi
  `break`    Menghentikan perulangan
  `raise`    Memunculkan exception atau error

#### E. Status HTTP yang umum

    Status Makna
  -------- -----------------------
       200 OK / berhasil
       201 Created
       400 Bad Request
       401 Unauthorized
       403 Forbidden
       404 Not Found
       422 Unprocessable Entity
       500 Internal Server Error

------------------------------------------------------------------------

## 5. Menjalankan API secara Lokal

Instal library yang dibutuhkan:

``` bash
pip install fastapi uvicorn pandas
```

Jalankan server:

``` bash
uvicorn main:app --reload
```

Perintah tersebut mengasumsikan nama file Python adalah `main.py` dan
objek FastAPI bernama `app`.

Keterangan:

-   `main`: nama file Python tanpa ekstensi `.py`.
-   `app`: nama objek FastAPI.
-   `--reload`: server otomatis memuat ulang ketika kode berubah.

### URL untuk pengujian

  Tujuan                URL
  --------------------- --------------------------------
  Halaman utama         `http://127.0.0.1:8000/`
  Seluruh data          `http://127.0.0.1:8000/data`
  Data berdasarkan ID   `http://127.0.0.1:8000/data/1`
  Dokumentasi API       `http://127.0.0.1:8000/docs`

`/docs` menampilkan dokumentasi interaktif Swagger UI yang dibuat
otomatis oleh FastAPI. Pengguna dapat mencoba endpoint melalui tombol
**Try it out**.

------------------------------------------------------------------------

## 6. Deployment API ke Vercel

**Deployment** adalah proses mempublikasikan aplikasi agar dapat diakses
melalui internet.

Alur umum yang dipelajari:

1.  Membuat repository GitHub.
2.  Mengunggah source code API.
3.  Membuat atau masuk ke akun Vercel.
4.  Menghubungkan GitHub dengan Vercel.
5.  Import repository.
6.  Menyiapkan konfigurasi deployment.
7.  Deploy project.
8.  Mengakses API melalui URL publik.

### File yang disebut dalam materi

  -----------------------------------------------------------------------
  File                                Kegunaan
  ----------------------------------- -----------------------------------
  `main.py`                           Source code API

  `requirements.txt`                  Daftar dependency Python

  `vercel.json`                       Konfigurasi deployment Vercel

  `package.json`                      Konfigurasi package Node.js; tidak
                                      selalu diperlukan untuk FastAPI
                                      berbasis Python
  -----------------------------------------------------------------------

Contoh `requirements.txt`:

``` text
fastapi
uvicorn
pandas
```

**Catatan:** konfigurasi deployment FastAPI di Vercel dapat bergantung
pada template dan runtime Python yang digunakan. Ikuti struktur file
dari materi atau template deployment yang sedang dipakai; `package.json`
bukan file wajib untuk semua proyek FastAPI.

------------------------------------------------------------------------

## 7. Non-Graded Challenge 10 -- API

### Tujuan tugas

Membuat API menggunakan FastAPI untuk menyediakan data cuaca berdasarkan
lokasi.

Tugas meminta penggunaan:

-   FastAPI.
-   Dictionary sebagai penyimpanan data sementara.
-   `HTTPException` untuk menangani error.
-   API Key untuk autentikasi.
-   Dua endpoint: `/weather/{location}` dan `/authenticate`.

### Data cuaca

  Location          Temperature Condition
  --------------- ------------- -----------
  New York City            15°C Cloudy
  Los Angeles              25°C Sunny
  Chicago                  10°C Rainy

### Endpoint 1: `/weather/{location}`

Endpoint ini mengambil informasi cuaca berdasarkan lokasi.

Contoh URL:

``` text
/weather/New York City
```

Contoh response:

``` json
{
    "location": "New York City",
    "temperature": 15,
    "condition": "Cloudy"
}
```

Jika lokasi tidak tersedia di dictionary, API harus mengembalikan HTTP
404.

### Endpoint 2: `/authenticate`

Endpoint ini menangani autentikasi menggunakan API Key.

Konsepnya:

-   API Key benar → autentikasi berhasil.
-   API Key salah atau tidak diberikan → akses ditolak.

Untuk praktik yang lebih aman, API Key dikirim melalui HTTP header,
bukan ditulis langsung di URL.

------------------------------------------------------------------------

## 8. Contoh Implementasi NGC 10

Berikut contoh implementasi untuk memahami hubungan endpoint,
dictionary, autentikasi, dan error handling.

### File `main.py`

``` python
from fastapi import FastAPI, HTTPException, Header

app = FastAPI()

# 1. Database sementara menggunakan dictionary
weather_data = {
    "New York City": {
        "temperature": 15,
        "condition": "Cloudy"
    },
    "Los Angeles": {
        "temperature": 25,
        "condition": "Sunny"
    },
    "Chicago": {
        "temperature": 10,
        "condition": "Rainy"
    }
}

# 2. API Key untuk latihan
API_KEY = "h8-secret-key"


# 3. Endpoint autentikasi
@app.get("/authenticate")
def authenticate(x_api_key: str = Header(None)):

    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    return {
        "message": "Authentication successful!"
    }


# 4. Endpoint weather
@app.get("/weather/{location}")
def get_weather(
    location: str,
    x_api_key: str = Header(None)
):

    # Validasi API Key
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )

    # Validasi lokasi
    if location not in weather_data:
        raise HTTPException(
            status_code=404,
            detail="Location not found!"
        )

    # Mengembalikan data cuaca
    return {
        "location": location,
        "temperature": weather_data[location]["temperature"],
        "condition": weather_data[location]["condition"]
    }
```

### Penjelasan kode

1.  `weather_data` adalah dictionary yang menyimpan data cuaca tiga
    kota.
2.  `API_KEY` menyimpan kunci autentikasi untuk latihan.
3.  `Header(None)` membaca nilai header `x-api-key`. Jika tidak ada,
    nilainya `None`.
4.  Endpoint `/authenticate` memeriksa API Key.
5.  Endpoint `/weather/{location}` memeriksa API Key terlebih dahulu.
6.  Jika API Key salah, API mengembalikan HTTP 401.
7.  Jika lokasi tidak ada, API mengembalikan HTTP 404.
8.  Jika semua pemeriksaan berhasil, API mengembalikan data cuaca.

**Catatan keamanan:** API Key statis di atas hanya untuk latihan. Untuk
aplikasi sungguhan, simpan kunci dalam environment variable atau secret
manager, jangan commit rahasia ke GitHub, dan gunakan HTTPS.

### File `requirements.txt`

``` text
fastapi
uvicorn
```

Untuk deployment, siapkan konfigurasi Vercel sesuai runtime Python dan
template yang digunakan.

------------------------------------------------------------------------

## 9. Ringkasan Konsep yang Wajib Dipahami

  Konsep               Hal yang perlu dikuasai
  -------------------- ------------------------------------------
  API                  Komunikasi antar aplikasi
  FastAPI              Framework untuk membuat API
  Decorator            Mendaftarkan endpoint
  HTTP GET             Meminta data
  Path parameter       Mengambil parameter dari URL
  Pandas               Membaca dan mengolah CSV
  `to_dict()`          Mengubah DataFrame menjadi dictionary
  `orient="records"`   Mengubah setiap baris menjadi dictionary
  Boolean indexing     Memfilter data
  `HTTPException`      Mengirimkan error HTTP
  API Key              Mengautentikasi akses API
  Deployment           Mempublikasikan API ke internet

------------------------------------------------------------------------

## 10. Mini Quiz W3D2AM

Coba jawab pertanyaan berikut untuk menguji pemahaman.

### Soal 1

Apa fungsi `@app.get("/data")`?

A. Membuat database\
B. Mendaftarkan endpoint GET\
C. Membaca file CSV\
D. Menghapus data

### Soal 2

Apa fungsi `orient="records"`?

A. Mengubah DataFrame menjadi list of dictionaries\
B. Menghapus index\
C. Mengurutkan data\
D. Mengubah CSV menjadi Excel

### Soal 3

Apa yang terjadi jika ID tidak ditemukan dan kita menggunakan
`HTTPException` dengan status 404?

A. Mengembalikan data kosong dengan status 200\
B. Menghentikan seluruh server\
C. Mengembalikan error Not Found\
D. Membuat ID baru

### Soal 4

Mengapa API Key diperlukan?

A. Untuk membaca CSV\
B. Untuk mengautentikasi pengguna API\
C. Untuk mengubah DataFrame\
D. Untuk menjalankan Pandas

### Kunci jawaban dan pembahasan

1.  **B** --- Decorator `@app.get()` mendaftarkan endpoint yang menerima
    HTTP GET.
2.  **A** --- Setiap baris DataFrame menjadi dictionary dan seluruhnya
    dikumpulkan dalam list.
3.  **C** --- HTTP 404 menunjukkan resource yang diminta tidak
    ditemukan.
4.  **B** --- API Key digunakan untuk memeriksa apakah peminta memiliki
    kredensial akses yang benar.

------------------------------------------------------------------------

## 11. Langkah Belajar Berikutnya

Setelah memahami materi:

1.  Buat file `main.py` dari awal.
2.  Buat dictionary `weather_data`.
3.  Buat endpoint `/authenticate`.
4.  Buat endpoint `/weather/{location}`.
5.  Uji API Key yang benar dan salah.
6.  Uji lokasi yang tersedia dan tidak tersedia.
7.  Jalankan API secara lokal.
8.  Coba dokumentasi interaktif di `/docs`.
9.  Push project ke repository GitHub.
10. Deploy ke Vercel dengan nama project `h8-ngc-api`, sesuai instruksi
    NGC.

**Saran belajar:** jangan hanya menghafal kode. Pastikan memahami alur
request → validasi → proses data → response, karena pola ini akan sering
digunakan saat membuat API untuk proyek Data Science dan Data
Engineering.

------------------------------------------------------------------------

## Referensi Hacktiv8

-   [PDF materi API -- Day 2
    AM](https://www.kode.id/courses/take/full-time-data-analytics-phase-0/pdfs/47204487-day-2-am-api)
-   [Colab -- API Basic
    Syntax](https://colab.research.google.com/github/FTDS-learning-materials/phase-0/blob/v2.4/w3/P0W3D2AM%20-%20API%20-%20Basic%20Syntax.ipynb)
-   [Colab -- API
    Deployment](https://colab.research-materials/phase-0/blob/v2.4/w3/P0W3D2AM%20-%20API%20-%20Deployment.ipynb)
-   [Non-Graded Challenge 10 --
    API](https://www.kode.id/courses/take/full-time-data-analytics-phase-0/pdfs/47397509-non-graded-challenge-10)
-   [FastAPI Documentation](https://fastapi.tiangolo.com/)
-   [Vercel Documentation](https://vercel.com/docs)

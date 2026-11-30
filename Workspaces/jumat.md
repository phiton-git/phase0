

## 

### Skenario 1: Satu Sesi Olahraga Tunggal
```python
def hitung_kalori(olahraga, durasi):
    # Data kalori per menit untuk setiap olahraga
    kalori_per_menit = {
        'berlari': 10,
        'bersepeda': 8,
        'berenang': 12
    }
    
    # Menyamakan format teks ke huruf kecil
    olahraga_kecil = olahraga.lower()
    
    if olahraga_kecil in kalori_per_menit:
        return kalori_per_menit[olahraga_kecil] * durasi
    else:
        return 0

# --- Uji Coba Skenario 1 ---
print("Berenang 60 menit:", hitung_kalori(durasi=60, olahraga='berenang'))   # Output: 720
print("Berlari 15 menit:", hitung_kalori(durasi=15, olahraga='berlari'))     # Output: 150
print("Bersepeda 20 menit:", hitung_kalori(durasi=20, olahraga='bersepeda')) # Output: 160
```

### Skenario 2: Beberapa Olahraga dengan Durasi yang Sama (`*args`)
```python
def total_kalori_sesi(*daftar_olahraga, durasi):
    total_kalori = 0
    
    # Menghitung total kalori dari setiap olahraga menggunakan fungsi Skenario 1
    for olahraga in daftar_olahraga:
        total_kalori += hitung_kalori(olahraga=olahraga, durasi=durasi)
        
    return total_kalori

# --- Uji Coba Skenario 2 ---
print("Sesi 1 (10 menit/olahraga):", total_kalori_sesi('berenang', 'bersepeda', durasi=10))            # Output: 200
print("Sesi 2 (5 menit/olahraga):", total_kalori_sesi('berenang', 'berlari', 'bersepeda', durasi=5))   # Output: 150
```

### Skenario 3: Beberapa Olahraga dengan Durasi Berbeda (`**kwargs`)
```python
def total_kalori_kustom(**daftar_olahraga):
    total_kalori = 0
    
    # Mengambil nama olahraga (key) dan durasi masing-masing (value)
    for olahraga, durasi in daftar_olahraga.items():
        total_kalori += hitung_kalori(olahraga=olahraga, durasi=durasi)
        
    return total_kalori

# --- Uji Coba Skenario 3 ---
print("Sesi Kustom:", total_kalori_kustom(berenang=10, berlari=5, bersepeda=15)) # Output: 290
```

---

## 2. Flowchart

### Flowchart Skenario 1: `hitung_kalori(olahraga, durasi)`
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input: olahraga, durasi/]
    B --> C{Cek jenis olahraga}
    C -- "berlari" --> D[kalori_menit = 10]
    C -- "bersepeda" --> E[kalori_menit = 8]
    C -- "berenang" --> F[kalori_menit = 12]
    C -- "lainnya" --> G[kalori_menit = 0]
    D --> H[total = kalori_menit * durasi]
    E --> H
    F --> H
    G --> H
    H --> I[/Kembalikan total/]
    I --> J([Selesai])
```

### Flowchart Skenario 2: `total_kalori_sesi(*daftar_olahraga, durasi)`
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input: *daftar_olahraga, durasi/]
    B --> C[Set total_kalori = 0]
    C --> D{Masih ada data di daftar_olahraga?}
    D -- Ya --> E[Ambil olahraga berikutnya]
    E --> F["kalori = hitung_kalori(olahraga, durasi)"]
    F --> G[total_kalori += kalori]
    G --> D
    D -- Tidak --> H[/Kembalikan total_kalori/]
    H --> I([Selesai])
```

### Flowchart Skenario 3: `total_kalori_kustom(**daftar_olahraga)`
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input: **daftar_olahraga/]
    B --> C[Set total_kalori = 0]
    C --> D{Masih ada item di daftar_olahraga?}
    D -- Ya --> E[Ambil pasangan olahraga & durasi]
    E --> F["kalori = hitung_kalori(olahraga, durasi)"]
    F --> G[total_kalori += kalori]
    G --> D
    D -- Tidak --> H[/Kembalikan total_kalori/]
    H --> I([Selesai])
```




# LC1 Exercise - Calorie Tracker

## 1. Versi Standar (Sesuai Nama Fungsi di Soal)

### Kode Program Python

#### Scenario 1: Satu Sesi Olahraga Tunggal
```python
def calories_burned(exercise, duration):
    # Data kalori per menit untuk setiap olahraga
    calories_per_minute = {
        'berlari': 10,
        'bersepeda': 8,
        'berenang': 12
    }
    
    # Menormalisasi input huruf menjadi lowercase agar tidak case-sensitive
    exercise_lower = exercise.lower()
    
    if exercise_lower in calories_per_minute:
        return calories_per_minute[exercise_lower] * duration
    else:
        return 0

# --- Uji Coba Scenario 1 ---
print("Berenang 60 menit:", calories_burned(duration=60, exercise='berenang'))   # Output: 720
print("Berlari 15 menit:", calories_burned(duration=15, exercise='berlari'))     # Output: 150
print("Bersepeda 20 menit:", calories_burned(duration=20, exercise='bersepeda')) # Output: 160
```

#### Scenario 2: Beberapa Olahraga dengan Durasi yang Sama (`*args`)
```python
def total_calories_session(*exercises, duration):
    total_calories = 0
    
    # Iterasi setiap olahraga yang dimasukkan dan panggil function dari Scenario 1
    for exercise in exercises:
        total_calories += calories_burned(exercise=exercise, duration=duration)
        
    return total_calories

# --- Uji Coba Scenario 2 ---
print("Sesi 1 (10 menit/olahraga):", total_calories_session('berenang', 'bersepeda', duration=10))            # Output: 200
print("Sesi 2 (5 menit/olahraga):", total_calories_session('berenang', 'berlari', 'bersepeda', duration=5))   # Output: 150
```

#### Scenario 3: Beberapa Olahraga dengan Durasi Berbeda (`**kwargs`)
```python
def total_calories_custom(**exercises):
    total_calories = 0
    
    # Iterasi pasangan key (nama olahraga) dan value (durasi)
    for exercise, duration in exercises.items():
        total_calories += calories_burned(exercise=exercise, duration=duration)
        
    return total_calories

# --- Uji Coba Scenario 3 ---
print("Sesi Custom:", total_calories_custom(berenang=10, berlari=5, bersepeda=15)) # Output: 290
```

### Flowchart (Versi Standar)

#### Flowchart Scenario 1: `calories_burned(exercise, duration)`
```mermaid
flowchart TD
    A([Start]) --> B[/Input: exercise, duration/]
    B --> C{Cek jenis exercise}
    C -- "berlari" --> D[rate = 10]
    C -- "bersepeda" --> E[rate = 8]
    C -- "berenang" --> F[rate = 12]
    C -- "lainnya" --> G[rate = 0]
    D --> H[total = rate * duration]
    E --> H
    F --> H
    G --> H
    H --> I[/Return total/]
    I --> J([End])
```

#### Flowchart Scenario 2: `total_calories_session(*exercises, duration)`
```mermaid
flowchart TD
    A([Start]) --> B[/Input: *exercises, duration/]
    B --> C[Set total_calories = 0]
    C --> D{Masih ada olahraga di exercises?}
    D -- Ya --> E[Ambil exercise berikutnya]
    E --> F["kalori = calories_burned(exercise, duration)"]
    F --> G[total_calories += kalori]
    G --> D
    D -- Tidak --> H[/Return total_calories/]
    H --> I([End])
```

#### Flowchart Scenario 3: `total_calories_custom(**exercises)`
```mermaid
flowchart TD
    A([Start]) --> B[/Input: **exercises/]
    B --> C[Set total_calories = 0]
    C --> D{Masih ada item di exercises?}
    D -- Ya --> E[Ambil pasangan exercise & duration]
    E --> F["kalori = calories_burned(exercise, duration)"]
    F --> G[total_calories += kalori]
    G --> D
    D -- Tidak --> H[/Return total_calories/]
    H --> I([End])
```

---

## 2. Versi Full Bahasa Indonesia

### Kode Program Python

#### Skenario 1: Satu Sesi Olahraga Tunggal
```python
def hitung_kalori(olahraga, durasi):
    # Data kalori per menit untuk setiap olahraga
    kalori_per_menit = {
        'berlari': 10,
        'bersepeda': 8,
        'berenang': 12
    }
    
    # Menyamakan format teks ke huruf kecil
    olahraga_kecil = olahraga.lower()
    
    if olahraga_kecil in kalori_per_menit:
        return kalori_per_menit[olahraga_kecil] * durasi
    else:
        return 0

# --- Uji Coba Skenario 1 ---
print("Berenang 60 menit:", hitung_kalori(durasi=60, olahraga='berenang'))   # Output: 720
print("Berlari 15 menit:", hitung_kalori(durasi=15, olahraga='berlari'))     # Output: 150
print("Bersepeda 20 menit:", hitung_kalori(durasi=20, olahraga='bersepeda')) # Output: 160
```

#### Skenario 2: Beberapa Olahraga dengan Durasi yang Sama (`*args`)
```python
def total_kalori_sesi(*daftar_olahraga, durasi):
    total_kalori = 0
    
    # Menghitung total kalori dari setiap olahraga menggunakan fungsi Skenario 1
    for olahraga in daftar_olahraga:
        total_kalori += hitung_kalori(olahraga=olahraga, durasi=durasi)
        
    return total_kalori

# --- Uji Coba Skenario 2 ---
print("Sesi 1 (10 menit/olahraga):", total_kalori_sesi('berenang', 'bersepeda', durasi=10))            # Output: 200
print("Sesi 2 (5 menit/olahraga):", total_kalori_sesi('berenang', 'berlari', 'bersepeda', durasi=5))   # Output: 150
```

#### Skenario 3: Beberapa Olahraga dengan Durasi Berbeda (`**kwargs`)
```python
def total_kalori_kustom(**daftar_olahraga):
    total_kalori = 0
    
    # Mengambil nama olahraga (key) dan durasi masing-masing (value)
    for olahraga, durasi in daftar_olahraga.items():
        total_kalori += hitung_kalori(olahraga=olahraga, durasi=durasi)
        
    return total_kalori

# --- Uji Coba Skenario 3 ---
print("Sesi Kustom:", total_kalori_kustom(berenang=10, berlari=5, bersepeda=15)) # Output: 290
```

### Flowchart (Versi Full Bahasa Indonesia)

#### Flowchart Skenario 1: `hitung_kalori(olahraga, durasi)`
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input: olahraga, durasi/]
    B --> C{Cek jenis olahraga}
    C -- "berlari" --> D[kalori_menit = 10]
    C -- "bersepeda" --> E[kalori_menit = 8]
    C -- "berenang" --> F[kalori_menit = 12]
    C -- "lainnya" --> G[kalori_menit = 0]
    D --> H[total = kalori_menit * durasi]
    E --> H
    F --> H
    G --> H
    H --> I[/Kembalikan total/]
    I --> J([Selesai])
```

#### Flowchart Skenario 2: `total_kalori_sesi(*daftar_olahraga, durasi)`
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input: *daftar_olahraga, durasi/]
    B --> C[Set total_kalori = 0]
    C --> D{Masih ada data di daftar_olahraga?}
    D -- Ya --> E[Ambil olahraga berikutnya]
    E --> F["kalori = hitung_kalori(olahraga, durasi)"]
    F --> G[total_kalori += kalori]
    G --> D
    D -- Tidak --> H[/Kembalikan total_kalori/]
    H --> I([Selesai])
```

#### Flowchart Skenario 3: `total_kalori_kustom(**daftar_olahraga)`
```mermaid
flowchart TD
    A([Mulai]) --> B[/Input: **daftar_olahraga/]
    B --> C[Set total_kalori = 0]
    C --> D{Masih ada item di daftar_olahraga?}
    D -- Ya --> E[Ambil pasangan olahraga & durasi]
    E --> F["kalori = hitung_kalori(olahraga, durasi)"]
    F --> G[total_kalori += kalori]
    G --> D
    D -- Tidak --> H[/Kembalikan total_kalori/]
    H --> I([Selesai])
```



source :
https://share.google/aimode/vBC5Cu4uQY3fovzqV

# 📑 DOKUMENTASI STRATEGI KARIR & BRANDING DATA SCIENCE
**Framework: 4 ELMN Readiness | Target Platform: Upwork & Pasar Lokal**

---

## 🏛️ PART 1: The 4 ELMN Framework (Pondasi Utama)

Di dunia Data Science, **80% waktu habis untuk menyiapkan data**. Jika fondasi 4 poin dasar ini rapuh, kandidat akan gagal di tahap industri. 4 ELMN ini adalah pilar kesiapan kerja Anda:

* **E - Execution (Python Core & Logic)**
  * *Fokus:* Pembuatan fungsi (`def`), logika *looping*, alur kontrol data, serta pemahaman parameter dan nilai pengembalian (`return`).
* **L - Link (SQL & Relational Database)**
  * *Fokus:* Menghubungkan Python ke database server (PostgreSQL/pgAdmin 4). Mahir kueri data tingkat menengah (`SELECT`, `WHERE`, `JOIN`, `GROUP BY`).
* **M - Manipulation (Pandas & Data Wrangling)**
  * *Fokus:* Kilang pengolahan data kotor. Menangani *missing values* (`.fillna()`, `.dropna()`), *filtering*, *grouping*, dan optimasi transfer data besar menggunakan parameter `chunksize` pada `.to_sql()`.
* **N - Nexus (Architectural OOP)**
  * *Fokus:* Memahami cetak biru (*Class* dan *Object*), penggunaan variabel `self`, dan logika *passing parameter* dalam arsitektur OOP untuk membaca library pihak ketiga (seperti *Scikit-Learn* atau *TensorFlow*).

---

## ⚠️ PART 2: Realita Kesulitan & Struktur Bootcamp Hacktiv8

Kurikulum inti berjalan selama **12 minggu (3 bulan)** dengan pace yang sangat cepat (rata-rata 4 minggu per fase). Berdasarkan aturan administrasi resmi dari admin, jatah mengulang (*remidi*) hanya tersedia di fase awal dan tidak ada jatah remidi di Phase 2.

### Strategi Lini Masa 5 Bulan (Rekomendasi Terbaik)
1. **Bulan 1:** Phase 0 (Pertama kali membangun pondasi **4 ELMN**).
2. **Bulan 2: [Jatah Remidi 1] Mengulang Phase 0** → *Fokus mengunci muscle memory Pandas dan SQL.*
3. **Bulan 3:** Phase 1 (Pertama kali masuk ke *Machine Learning* & Statistik).
4. **Bulan 4: [Jatah Remidi 2] Mengulang Phase 1** → *Fokus mematangkan teori algoritma ML.*
5. **Bulan 5:** Phase 2 (Masuk ke *Deep Learning* & *Deployment* → **Harus Lulus Langsung**).

---

## 💰 PART 3: Peta Peluang & Estimasi Pendapatan Freelance

Pasar *freelance* (terutama Upwork) adalah jalur terbaik untuk menembus batasan kaku lowongan kerja kantoran konvensional terkait faktor usia (42+) atau ijazah kelulusan tahun 2005. Klien internasional hanya peduli pada kemampuan penyelesaian masalah.

### Perbandingan Tarif Freelance (Lokal vs Internasional)

| Paket Keahlian | Fokus Pekerjaan | Tarif Lokal (Indonesia) | Tarif Luar Negeri (Upwork) |
| :--- | :--- | :--- | :--- |
| **4 ELMN Dasar** | *Data Cleansing, Data Integration, Scripting* | **Rp 500.000 – Rp 2.500.000** <br>per proyek/skrip | **\$15 – \$30 / jam** <br>*(Akun baru mulai dari \$15/jam)* |
| **4 ELMN + ML** | *Predictive Modeling, Churn, Segmentation* | **Rp 5.000.000 – Rp 15.000.000** <br>per proyek | **\$25 – \$50 / jam** |
| **4 ELMN + ML + DL** | *Computer Vision, NLP, AI Deployment* | **Rp 15.000.000 – Rp 35.000.000+** <br>per proyek | **\$50 – \$120+ / jam** <br>*(Bulanan: \$2.000 - \$5.000+)* |

---

## 💼 PART 4: Aset Salinan Profil & Lamaran Upwork

### A. Draf Profil Upwork (Overview Bio)
* **Title:** Data Scientist & AI Engineer | 4 ELMN Data Operations Specialist
* **Hourly Rate:** \$15.00 / hr

```text
Are you struggling with messy datasets, sluggish database queries, or AI models that fail in production? 

Many businesses rush into Machine Learning and Deep Learning, only to realize their data foundation is broken. That is where I come in. I specialize in building rock-solid data foundations and turning raw, chaotic data into high-performing AI solutions using my signature **4 ELMN Framework**.

With a strong technical background and a disciplined approach to problem-solving, I help companies clean, optimize, and deploy data pipelines that drive real business growth.

### 🛡️ The 4 ELMN Framework I Bring to Your Project:

* **E - Execution (Python Core & Logic):** Writing clean, efficient, and well-structured code. I master functional logic and object parameters to automate repetitive data tasks seamlessly.
* **L - Link (SQL & Relational Database):** Connecting and querying enterprise databases (PostgreSQL/pgAdmin). I build precise queries using complex JOINs and GROUP BY to extract exactly what your business needs.
* **M - Manipulation (Pandas & Data Wrangling):** Cleaning messy CSV/Excel files and handling missing values. I optimize large-scale data transfers using advanced Pandas techniques like chunksize parameters to prevent system crashes.
* **N - Nexus (Architectural OOP):** Structuring code using Object-Oriented Programming blueprints. This ensures your data pipelines are scalable, clean, and easily integrated with third-party libraries.

### 📈 Advanced AI Solutions:
Once the 4 ELMN foundation is locked, I scale your data into smart applications:
* **Machine Learning:** Predictive modeling, customer churn analysis, and market segmentation using Scikit-Learn.
* **Deep Learning & Deployment:** Advanced Computer Vision and NLP model implementation, packaged neatly into APIs ready for your production environment.

### Why Choose Me?
I do not just deliver code; I deliver business efficiency. I focus heavily on clear text communication, strict deadline discipline, and robust troubleshooting. Let’s clean your data and build your AI solutions the right way.

Click the "Invite to Job" button, and let's discuss how we can optimize your data operations today!
```

### B. Draf Proposal Template (Cover Letter)
```text
Hi [Nama Klien jika ada, jika tidak ada hapus bagian ini],

I noticed your project needs a reliable specialist to [masukkan inti masalah klien, contoh: clean a messy Excel dataset]. 

Many data projects fail or slow down because the core foundation is rushed. I solve this exact problem using my **4 ELMN Framework**, ensuring your data operations are clean, stable, and ready for advanced analytics or AI.

Here is how my 4 ELMN framework will bring value to your project:
* E (Execution): I write clean Python logic to automate your data tasks efficiently.
* L (Link): I build optimized SQL queries to extract data precisely without breaking server performance.
* M (Manipulation): I use advanced Pandas techniques (like chunksize parameters) to clean and merge large datasets without memory crashes.
* N (Nexus): I structure the code using clear OOP principles so it easily integrates into your main system.

Whether you just need this data cleaned immediately or plan to scale it into Machine Learning/Deep Learning models later, I ensure the foundation is built flawlessly.

I am highly disciplined with text communication and deadlines. I have attached my GitHub portfolio to this proposal so you can see my production-ready code in action.

Let's hop on a quick chat to discuss your data structure. When are you available this week?

Best regards,
[Nama Anda]
```

---

## 🛠️ PART 5: Strategi Portofolio GitHub (Storytelling Bisnis)
Jangan menamai tugas dengan nama akademis. Ubah cara menulis file `README.md` repositori Anda menjadi berorientasi proyek klien:
1. **Judul:** Fokus pada solusi bisnis (Contoh: *Automated Bikeshare Data Wrangling Pipeline*).
2. **The Problem:** Narasikan masalah data kotor atau *crash* memori database yang dihadapi perusahaan fiktif/nyata.
3. **The Solution:** Tunjukkan potongan kode optimasi Anda (misal: penanganan *missing values* dengan Pandas atau parameter `chunksize` pada SQL).
4. **Business Impact:** Tuliskan dampak efisiensi waktu setelah menggunakan skrip otomatisasi Anda.

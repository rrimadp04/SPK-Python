## Author

| | |
|---|---|
| Nama | Rima Dwi Puspitasari|
| NPM | 2315061038 |
| Mata Kuliah | Sistem Penunjang Keputusan |

---

# 👔 Profile Matching — Pemilihan Karyawan Terbaik

Implementasi metode **Profile Matching** untuk menentukan karyawan terbaik berdasarkan kedekatan profil karyawan terhadap profil target yang telah ditentukan.

---

## 📌 Apa itu Profile Matching?

Profile Matching adalah metode pengambilan keputusan yang membandingkan kompetensi individu dengan kompetensi yang dibutuhkan (profil target/ideal). Prinsip kerjanya:

> Semakin kecil **GAP** antara nilai karyawan dan nilai target, semakin besar bobotnya, dan semakin layak karyawan tersebut.

Kriteria dibagi menjadi dua kelompok:
- **Core Factor (CF)** — kriteria utama yang paling berpengaruh
- **Secondary Factor (SF)** — kriteria pendukung

---

## 📂 Studi Kasus

**Masalah:** Menentukan karyawan terbaik dari 4 kandidat berdasarkan 4 kriteria kompetensi.

### Data Karyawan

| Nama      | Disiplin | Tanggung Jawab | Komunikasi | Kerjasama |
|-----------|----------|----------------|------------|-----------|
| Rima      | 6        | 7              | 4          | 5         |
| Friskilla | 7        | 7              | 4          | 3         |
| Naomi     | 4        | 5              | 7          | 5         |
| Naisyah   | 3        | 6              | 7          | 3         |

> Nilai menggunakan skala **1–7**

### Profil Target

| Disiplin | Tanggung Jawab | Komunikasi | Kerjasama |
|----------|----------------|------------|-----------|
| 6        | 7              | 5          | 7         |

### Kriteria, Tipe, dan Bobot

| Kriteria       | Tipe            | Bobot |
|----------------|-----------------|-------|
| Disiplin       | Core Factor     | 60%   |
| Tanggung Jawab | Core Factor     | 60%   |
| Komunikasi     | Secondary Factor| 40%   |
| Kerjasama      | Secondary Factor| 40%   |

---

## ⚙️ Cara Pengerjaan (Langkah-langkah Profile Matching)

### Langkah 1 — Menentukan Kriteria

Tentukan kriteria penilaian yang akan digunakan. Pada studi kasus ini terdapat 4 kriteria:

```
1. Disiplin
2. Tanggung Jawab
3. Komunikasi
4. Kerjasama
```

---

### Langkah 2 — Menentukan Core Factor dan Secondary Factor

Klasifikasikan setiap kriteria ke dalam CF atau SF:

- **Core Factor (CF):** Disiplin, Tanggung Jawab
- **Secondary Factor (SF):** Komunikasi, Kerjasama

---

### Langkah 3 — Menentukan Bobot CF dan SF

```
Bobot Core Factor      = 0.6  (60%)
Bobot Secondary Factor = 0.4  (40%)
```

Total bobot harus = 1.0 (100%)

---

### Langkah 4 — Input Data Karyawan dan Profil Target

Kumpulkan nilai tiap karyawan untuk setiap kriteria (skala 1–7), lalu tentukan nilai profil target sebagai acuan ideal.

---

### Langkah 5 — Tabel Konversi GAP ke Bobot

GAP dihitung dengan rumus:

```
GAP = Nilai Karyawan - Nilai Target
```

Konversi nilai GAP ke bobot menggunakan tabel berikut:

| GAP | Bobot | Keterangan                        |
|-----|-------|-----------------------------------|
|  0  | 5.0   | Tidak ada selisih (sempurna)      |
|  1  | 4.5   | Kelebihan 1 tingkat               |
| -1  | 4.0   | Kekurangan 1 tingkat              |
|  2  | 3.5   | Kelebihan 2 tingkat               |
| -2  | 3.0   | Kekurangan 2 tingkat              |
|  3  | 2.5   | Kelebihan 3 tingkat               |
| -3  | 2.0   | Kekurangan 3 tingkat              |
|  4  | 1.5   | Kelebihan 4 tingkat               |
| -4  | 1.0   | Kekurangan 4 tingkat              |

> Semakin kecil GAP → bobot semakin besar → karyawan semakin sesuai profil target

---

### Langkah 6 — Perhitungan GAP

Hitung selisih nilai tiap karyawan terhadap profil target:

| Nama      | GAP Disiplin | GAP Tanggung Jawab | GAP Komunikasi | GAP Kerjasama |
|-----------|--------------|--------------------|----------------|---------------|
| Rima      | 6 - 6 = **0**  | 7 - 7 = **0**    | 4 - 5 = **-1** | 5 - 7 = **-2** |
| Friskilla | 7 - 6 = **1**  | 7 - 7 = **0**    | 4 - 5 = **-1** | 3 - 7 = **-4** |
| Naomi     | 4 - 6 = **-2** | 5 - 7 = **-2**   | 7 - 5 = **2**  | 5 - 7 = **-2** |
| Naisyah   | 3 - 6 = **-3** | 6 - 7 = **-1**   | 7 - 5 = **2**  | 3 - 7 = **-4** |

---

### Langkah 7 — Konversi GAP ke Bobot

Setiap nilai GAP dikonversi ke bobot menggunakan tabel di atas:

| Nama      | Bobot Disiplin | Bobot Tanggung Jawab | Bobot Komunikasi | Bobot Kerjasama |
|-----------|----------------|----------------------|------------------|-----------------|
| Rima      | 5.0            | 5.0                  | 4.0              | 3.0             |
| Friskilla | 4.5            | 5.0                  | 4.0              | 1.0             |
| Naomi     | 3.0            | 3.0                  | 3.5              | 3.0             |
| Naisyah   | 2.0            | 4.0                  | 3.5              | 1.0             |

---

### Langkah 8 — Perhitungan Core Factor (CF)

Rata-rata bobot dari kriteria yang termasuk Core Factor:

```
CF = Total Bobot Core Factor / Jumlah Core Factor
```

| Nama      | CF Disiplin | CF Tanggung Jawab | Nilai CF              |
|-----------|-------------|-------------------|-----------------------|
| Rima      | 5.0         | 5.0               | (5.0 + 5.0) / 2 = **5.00** |
| Friskilla | 4.5         | 5.0               | (4.5 + 5.0) / 2 = **4.75** |
| Naomi     | 3.0         | 3.0               | (3.0 + 3.0) / 2 = **3.00** |
| Naisyah   | 2.0         | 4.0               | (2.0 + 4.0) / 2 = **3.00** |

---

### Langkah 9 — Perhitungan Secondary Factor (SF)

Rata-rata bobot dari kriteria yang termasuk Secondary Factor:

```
SF = Total Bobot Secondary Factor / Jumlah Secondary Factor
```

| Nama      | SF Komunikasi | SF Kerjasama | Nilai SF              |
|-----------|---------------|--------------|-----------------------|
| Rima      | 4.0           | 3.0          | (4.0 + 3.0) / 2 = **3.50** |
| Friskilla | 4.0           | 1.0          | (4.0 + 1.0) / 2 = **2.50** |
| Naomi     | 3.5           | 3.0          | (3.5 + 3.0) / 2 = **3.25** |
| Naisyah   | 3.5           | 1.0          | (3.5 + 1.0) / 2 = **2.25** |

---

### Langkah 10 — Perhitungan Nilai Akhir

Gabungkan CF dan SF menggunakan bobot yang telah ditentukan:

```
Nilai Akhir = (0.6 × CF) + (0.4 × SF)
```

| Nama      | CF   | SF   | Nilai Akhir                          |
|-----------|------|------|--------------------------------------|
| Rima      | 5.00 | 3.50 | (0.6 × 5.00) + (0.4 × 3.50) = **4.40** |
| Friskilla | 4.75 | 2.50 | (0.6 × 4.75) + (0.4 × 2.50) = **3.85** |
| Naomi     | 3.00 | 3.25 | (0.6 × 3.00) + (0.4 × 3.25) = **3.10** |
| Naisyah   | 3.00 | 2.25 | (0.6 × 3.00) + (0.4 × 2.25) = **2.70** |

---

### Langkah 11 — Ranking

Urutkan karyawan berdasarkan nilai akhir dari terbesar ke terkecil:

| Rank | Nama      | CF   | SF   | Nilai Akhir |
|------|-----------|------|------|-------------|
| 🏆 1 | **Rima**  | 5.00 | 3.50 | **4.40**    |
| 2    | Friskilla | 4.75 | 2.50 | 3.85        |
| 3    | Naomi     | 3.00 | 3.25 | 3.10        |
| 4    | Naisyah   | 3.00 | 2.25 | 2.70        |

---

## ✅ Kesimpulan

**Karyawan terbaik adalah Rima** dengan nilai akhir **4.4000**.

Rima terpilih karena:
- GAP pada Core Factor (Disiplin & Tanggung Jawab) = **0** untuk keduanya → bobot maksimal 5.0
- Nilai CF tertinggi = **5.00** dari semua kandidat
- Profil Rima paling mendekati profil target yang ditetapkan perusahaan
- Meskipun SF-nya bukan yang tertinggi, dominasi bobot CF (60%) membuatnya unggul secara keseluruhan

---

## 🚀 Cara Menjalankan

```bash
python profile_matching.py
```

Program berjalan secara **interaktif** — kamu akan diminta memasukkan:
1. Jumlah dan nama kriteria
2. Tipe tiap kriteria (CF/SF)
3. Bobot CF dan SF
4. Jumlah karyawan beserta nilainya
5. Nilai profil target

> Tidak memerlukan library eksternal selain `pandas`.

---

## 📊 Presentasi

Slide presentasi tersedia di:
[Google Slides — Profile Matching Pemilihan Karyawan Terbaik](https://docs.google.com/presentation/d/171cCVDI4OWZwJA8IxkBsvOLKZGHDLqjLBxpR0wEYxIE/edit?slide=id.p6#slide=id.p6)

---

## 🗂️ Struktur File

```
Profile-Matching/
├── profile_matching.py    # Implementasi metode Profile Matching
└── README.md              # Dokumentasi ini
```

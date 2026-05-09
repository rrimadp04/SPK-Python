## Author

| | |
|---|---|
| Nama | Rima Dwi Puspitasari |
| NPM | 2315061038 |
| Mata Kuliah | Sistem Penunjang Keputusan |

---

# 🎓 TOPSIS — Pemilihan Penerima Beasiswa

Implementasi metode **TOPSIS** *(Technique for Order of Preference by Similarity to Ideal Solution)* untuk menentukan penerima beasiswa terbaik berdasarkan beberapa kriteria.

---

## 📌 Apa itu TOPSIS?

TOPSIS adalah metode pengambilan keputusan multi-kriteria (MCDM) yang bekerja dengan prinsip:

> Alternatif terbaik adalah yang **paling dekat** dengan solusi ideal positif dan **paling jauh** dari solusi ideal negatif.

Metode ini banyak digunakan dalam sistem pendukung keputusan (SPK) karena sederhana, logis, dan mudah diimplementasikan.

---

## 📂 Studi Kasus

**Masalah:** Menentukan mahasiswa yang paling layak menerima beasiswa dari 5 calon (A1–A5) berdasarkan 5 kriteria.

### Data Alternatif

| Alternatif | Penghasilan Ortu | Tanggungan | IPK | Semester | Usia |
|------------|-----------------|------------|-----|----------|------|
| A1         | 5               | 3          | 3.2 | 4        | 20   |
| A2         | 4               | 2          | 3.5 | 5        | 21   |
| A3         | 3               | 4          | 3.8 | 6        | 19   |
| A4         | 2               | 5          | 3.6 | 6        | 18   |
| A5         | 1               | 3          | 3.9 | 7        | 22   |

### Kriteria, Bobot, dan Tipe

| Kriteria         | Bobot | Tipe    | Keterangan                                      |
|------------------|-------|---------|--------------------------------------------------|
| Penghasilan Ortu | 5     | Cost    | Semakin kecil penghasilan, semakin layak         |
| Tanggungan       | 4     | Benefit | Semakin banyak tanggungan, semakin layak         |
| IPK              | 5     | Benefit | Semakin tinggi IPK, semakin layak                |
| Semester         | 3     | Benefit | Semakin tinggi semester, semakin layak           |
| Usia             | 2     | Cost    | Semakin muda usia, semakin diprioritaskan        |

---

## ⚙️ Cara Pengerjaan (Langkah-langkah TOPSIS)

### Langkah 1 — Matriks Keputusan

Susun data awal ke dalam matriks keputusan berukuran **m × n** (m alternatif, n kriteria).

```
A1 → [5.0, 3.0, 3.2, 4.0, 20.0]
A2 → [4.0, 2.0, 3.5, 5.0, 21.0]
A3 → [3.0, 4.0, 3.8, 6.0, 19.0]
A4 → [2.0, 5.0, 3.6, 6.0, 18.0]
A5 → [1.0, 3.0, 3.9, 7.0, 22.0]
```

---

### Langkah 2 — Normalisasi Matriks

Setiap nilai dinormalisasi menggunakan rumus:

```
r_ij = x_ij / sqrt(Σ x_ij²)
```

Hitung akar jumlah kuadrat tiap kolom terlebih dahulu:

| Kriteria         | Akar Jumlah Kuadrat |
|------------------|---------------------|
| Penghasilan Ortu | 7.4162              |
| Tanggungan       | 7.9373              |
| IPK              | 8.0685              |
| Semester         | 12.7279             |
| Usia             | 44.8330             |

Hasil matriks normalisasi:

| Alternatif | Penghasilan Ortu | Tanggungan | IPK    | Semester | Usia   |
|------------|-----------------|------------|--------|----------|--------|
| A1         | 0.6742          | 0.3780     | 0.3966 | 0.3143   | 0.4461 |
| A2         | 0.5394          | 0.2520     | 0.4338 | 0.3928   | 0.4684 |
| A3         | 0.4045          | 0.5040     | 0.4710 | 0.4714   | 0.4238 |
| A4         | 0.2697          | 0.6299     | 0.4462 | 0.4714   | 0.4015 |
| A5         | 0.1348          | 0.3780     | 0.4834 | 0.5500   | 0.4907 |

---

### Langkah 3 — Normalisasi Terbobot

Kalikan setiap nilai normalisasi dengan bobot kriterianya:

```
v_ij = w_j × r_ij
```

Hasil matriks terbobot:

| Alternatif | Penghasilan Ortu | Tanggungan | IPK    | Semester | Usia   |
|------------|-----------------|------------|--------|----------|--------|
| A1         | 3.3710          | 1.5119     | 1.9830 | 0.9428   | 0.8922 |
| A2         | 2.6968          | 1.0079     | 2.1689 | 1.1785   | 0.9368 |
| A3         | 2.0226          | 2.0158     | 2.3548 | 1.4142   | 0.8476 |
| A4         | 1.3484          | 2.5198     | 2.2309 | 1.4142   | 0.8030 |
| A5         | 0.6742          | 1.5119     | 2.4168 | 1.6499   | 0.9814 |

---

### Langkah 4 — Solusi Ideal Positif (A+) dan Negatif (A-)

- **A+ (Ideal Positif):** nilai terbaik tiap kriteria
  - Benefit → ambil nilai **maksimum**
  - Cost → ambil nilai **minimum**

- **A- (Ideal Negatif):** nilai terburuk tiap kriteria
  - Benefit → ambil nilai **minimum**
  - Cost → ambil nilai **maksimum**

| Solusi | Penghasilan Ortu | Tanggungan | IPK    | Semester | Usia   |
|--------|-----------------|------------|--------|----------|--------|
| A+     | 0.6742          | 2.5198     | 2.4168 | 1.6499   | 0.8030 |
| A-     | 3.3710          | 1.0079     | 1.9830 | 0.9428   | 0.9814 |

---

### Langkah 5 — Jarak ke Solusi Ideal

Hitung jarak Euclidean setiap alternatif ke A+ dan A-:

```
D+_i = sqrt(Σ (v_ij - A+_j)²)
D-_i = sqrt(Σ (v_ij - A-_j)²)
```

| Alternatif | D+ (jarak ke ideal positif) | D- (jarak ke ideal negatif) |
|------------|-----------------------------|-----------------------------|
| A1         | 2.997454                    | 0.511789                    |
| A2         | 2.584221                    | 0.739360                    |
| A3         | 1.460663                    | 1.792327                    |
| A4         | 0.738013                    | 2.586915                    |
| A5         | 1.023579                    | 2.866159                    |

---

### Langkah 6 — Nilai Preferensi (C+)

Hitung nilai preferensi sebagai kedekatan relatif ke solusi ideal positif:

```
C+_i = D-_i / (D+_i + D-_i)
```

Nilai C+ berkisar antara 0–1. Semakin mendekati 1, semakin baik alternatif tersebut.

| Alternatif | Nilai C+ |
|------------|----------|
| A1         | 0.145840 |
| A2         | 0.222459 |
| A3         | 0.550978 |
| A4         | 0.778036 |
| A5         | 0.736851 |

---

### Langkah 7 — Ranking

Urutkan alternatif berdasarkan nilai C+ dari terbesar ke terkecil:

| Rank | Alternatif | Nilai C+ |
|------|------------|----------|
| 🏆 1 | **A4**     | 0.778036 |
| 2    | A5         | 0.736851 |
| 3    | A3         | 0.550978 |
| 4    | A2         | 0.222459 |
| 5    | A1         | 0.145840 |

---

## ✅ Kesimpulan

**Alternatif terbaik adalah A4** dengan nilai preferensi **0.778036**.

A4 merupakan calon penerima beasiswa yang paling layak karena:
- Memiliki penghasilan orang tua **paling rendah** (nilai 2) → sesuai kriteria *cost*
- Memiliki jumlah tanggungan **terbanyak** (nilai 5) → sesuai kriteria *benefit*
- IPK cukup tinggi (3.6) dan usia paling muda (18 tahun)
- Paling dekat ke solusi ideal positif (D+ = 0.738) dan paling jauh dari solusi ideal negatif (D- = 2.587)

---

## 🚀 Cara Menjalankan

```bash
python topsis.py
```

> Tidak memerlukan library eksternal, hanya menggunakan modul bawaan Python (`math`).

---

## 📊 Presentasi

Slide presentasi tersedia di:
[Google Slides — TOPSIS Pemilihan Penerima Beasiswa](https://docs.google.com/presentation/d/10aKpdph1u8Q9nIVGs_J2HyBT5MNvoyC9j4YbFNBcHAM/edit?slide=id.p11#slide=id.p11)

---

## 🗂️ Struktur File

```
TOPSIS/
├── topsis.py    # Implementasi metode TOPSIS
└── README.md    # Dokumentasi ini
```

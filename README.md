# SPK-Python

Repository ini berisi implementasi beberapa metode **Sistem Pendukung Keputusan (SPK)** menggunakan bahasa Python.

Project ini dibuat sebagai tugas implementasi metode SPK pada studi kasus yang berbeda-beda, meliputi:

* TOPSIS
* Profile Matching
* AHP (Analytical Hierarchy Process)

---

# Daftar Metode

## 1. TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)

Studi kasus:

* Pemilihan penerima beasiswa

Fitur:

* Matriks keputusan
* Normalisasi
* Matriks terbobot
* Solusi ideal positif dan negatif
* Nilai preferensi
* Ranking alternatif

Folder:

```text
TOPSIS/
```

---

## 2. Profile Matching

Studi kasus:

* Pemilihan karyawan terbaik

Fitur:

* Penentuan profil target
* Perhitungan GAP
* Konversi bobot GAP
* Core Factor (CF)
* Secondary Factor (SF)
* Nilai akhir dan ranking

Folder:

```text
Profile-Matching/
```

---

## 3. AHP (Analytical Hierarchy Process)

Studi kasus:

* Penentuan prioritas proyek konstruksi

Fitur:

* Matriks perbandingan berpasangan
* Normalisasi matriks
* Eigen vector
* Consistency Index (CI)
* Consistency Ratio (CR)
* Perhitungan bobot prioritas
* Ranking alternatif

Folder:

```text
AHP/
```

---

# Struktur Repository

```text
SPK-Python/
│
├── TOPSIS/
│   ├── topsis.py
│   └── README.md
│
├── Profile-Matching/
│   ├── profile_matching.py
│   └── README.md
│
├── AHP/
│   ├── ahp.py
│   └── README.md
│
└── README.md
```

---

# Tools dan Library

Project ini menggunakan:

* Python 3
* math
* numpy
* pandas

Install library:

```bash
pip install numpy pandas
```

---

# Cara Menjalankan

## TOPSIS

```bash
cd TOPSIS
python topsis.py
```

## Profile Matching

```bash
cd Profile-Matching
python profile_matching.py
```

## AHP

```bash
cd AHP
python ahp.py
```

---

# Presentasi

Link Slide Presentasi:

1. Topsis [https://docs.google.com/presentation/d/10aKpdph1u8Q9nIVGs_J2HyBT5MNvoyC9j4YbFNBcHAM/edit?usp=sharing](url)
2. Profile Matching [https://docs.google.com/presentation/d/171cCVDI4OWZwJA8IxkBsvOLKZGHDLqjLBxpR0wEYxIE/edit?usp=sharing](url)
3. AHP [https://docs.google.com/presentation/d/1KkspUJjvPGLP080MujL82clHJrsdFhmiQpawErOeApg/edit?usp=sharing](url)

---

# Tujuan Repository

Repository ini dibuat untuk:

* mempelajari implementasi metode SPK,
* memahami proses pengambilan keputusan multikriteria,
* serta menerapkan algoritma SPK menggunakan Python.

---

# Author

Nama : Rima Dwi Puspitasari
NPM : 2315061038
Mata Kuliah : Sistem Penunjang Keputusan

## Author

| | |
|---|---|
| Nama | Rima Dwi Puspitasari |
| NPM | 2315061038 |
| Mata Kuliah | Sistem Penunjang Keputusan |

---

# AHP — Penentuan Prioritas Proyek Konstruksi

Implementasi metode **AHP** *(Analytical Hierarchy Process)* untuk menentukan prioritas proyek yang harus dikerjakan terlebih dahulu oleh PT. Bangun Nusantara berdasarkan lima kriteria dan tiga alternatif jenis proyek.

Referensi: Kardila & Ranggadara (2020), JOINS Vol.5 No.1

---

## Apa itu AHP?

AHP adalah metode pengambilan keputusan multi-kriteria yang dikembangkan oleh Thomas L. Saaty. Prinsip kerjanya:

> Memecah masalah kompleks menjadi hierarki, lalu membandingkan setiap elemen secara berpasangan untuk mendapatkan bobot prioritas.

Tiga prinsip utama AHP:
- **Dekomposisi** — memecah masalah ke dalam hierarki (tujuan → kriteria → alternatif)
- **Perbandingan berpasangan** — menilai tingkat kepentingan relatif antar elemen
- **Uji konsistensi** — memastikan penilaian tidak saling bertentangan (CR <= 0.10)

---

## Studi Kasus

**Masalah:** PT. Bangun Nusantara adalah perusahaan jasa arsitektur dan konstruksi yang menangani banyak proyek secara bersamaan. Manajer proyek perlu menentukan jenis proyek mana yang harus diprioritaskan untuk alokasi sumber daya yang optimal.

### Hierarki Keputusan

```
TUJUAN: Menentukan Prioritas Proyek
         |
         |-- Biaya
         |-- Timeline
         |-- Resource       <- KRITERIA
         |-- Material
         |-- Rancangan
                  |
         .---------+---------.
    Konstruksi  Desain  Renovasi   <- ALTERNATIF
```

### Skala Perbandingan Saaty

| Nilai   | Keterangan                                 |
|---------|--------------------------------------------|
| 1       | Kedua elemen sama penting                  |
| 3       | Sedikit lebih penting                      |
| 5       | Lebih penting                              |
| 7       | Jelas lebih penting                        |
| 9       | Mutlak lebih penting                       |
| 2,4,6,8 | Nilai antara dua perimbangan berdekatan    |
| 1/n     | Kebalikan dari nilai n                     |

---

## Cara Pengerjaan (Langkah-langkah AHP)

AHP dikerjakan dalam 4 Tahap utama.

---

## Tahap A — Pembobotan Antar Kriteria

### Langkah 1 — Matriks Perbandingan Berpasangan Kriteria

Setiap kriteria dibandingkan satu sama lain menggunakan skala Saaty:

|           | Biaya | Timeline | Resource | Material | Rancangan |
|-----------|-------|----------|----------|----------|-----------|
| Biaya     | 1     | 2        | 1        | 2        | 1/2       |
| Timeline  | 1/2   | 1        | 2        | 3        | 1/3       |
| Resource  | 1     | 1/2      | 1        | 3        | 1/3       |
| Material  | 1/2   | 1/3      | 1/3      | 1        | 1/3       |
| Rancangan | 2     | 3        | 3        | 3        | 1         |

Pertimbangan penilaian:
- Rancangan dinilai paling penting karena menentukan kualitas proyek
- Biaya dan Timeline sama pentingnya sebagai faktor kendali proyek
- Material dinilai paling rendah karena dapat disesuaikan

### Langkah 2 — Jumlah Setiap Kolom

Jumlahkan semua nilai pada tiap kolom:

| Biaya  | Timeline | Resource | Material | Rancangan |
|--------|----------|----------|----------|-----------|
| 5.0000 | 6.8333   | 7.3333   | 12.0000  | 2.5000    |

### Langkah 3 — Normalisasi Matriks

Bagi setiap elemen dengan jumlah kolomnya:

```
r_ij = a_ij / jumlah kolom j
```

Setiap kolom hasil normalisasi harus berjumlah **1.0000**.

### Langkah 4 — Eigen Vector (Bobot Prioritas)

Rata-rata setiap baris dari matriks normalisasi:

```
Eigen Vector[i] = jumlah baris ke-i / n
```

| Kriteria  | Bobot  |
|-----------|--------|
| Rancangan | 0.3675 |
| Biaya     | 0.2191 |
| Timeline  | 0.1882 |
| Resource  | 0.1538 |
| Material  | 0.0714 |

Jumlah semua bobot = **1.0000**

### Langkah 5 — Menghitung lambda max

```
Weighted Sum = Matriks x Eigen Vector
lambda max   = rata-rata (Weighted Sum / Eigen Vector)
```

### Langkah 6 — Consistency Index (CI)

```
CI = (lambda max - n) / (n - 1)
```

### Langkah 7 — Consistency Ratio (CR)

```
CR = CI / IR
```

Nilai IR (Index Random) berdasarkan Saaty:

| n  | 1    | 2    | 3    | 4    | 5    | 6    | 7    | 8    | 9    | 10   |
|----|------|------|------|------|------|------|------|------|------|------|
| IR | 0.00 | 0.00 | 0.58 | 0.90 | 1.12 | 1.24 | 1.32 | 1.41 | 1.45 | 1.49 |

Jika **CR <= 0.10** maka matriks konsisten dan dapat diterima.

---

## Tahap B — Pembobotan Alternatif per Kriteria

Untuk setiap kriteria, ketiga alternatif dibandingkan secara berpasangan dengan langkah yang sama seperti Tahap A.

### Matriks Perbandingan — Kriteria Biaya

|            | Konstruksi | Desain | Renovasi |
|------------|------------|--------|----------|
| Konstruksi | 1          | 5      | 3        |
| Desain     | 1/5        | 1      | 1/3      |
| Renovasi   | 1/3        | 3      | 1        |

### Matriks Perbandingan — Kriteria Timeline

|            | Konstruksi | Desain | Renovasi |
|------------|------------|--------|----------|
| Konstruksi | 1          | 5      | 1        |
| Desain     | 1/5        | 1      | 1/5      |
| Renovasi   | 1          | 5      | 1        |

### Matriks Perbandingan — Kriteria Resource

|            | Konstruksi | Desain | Renovasi |
|------------|------------|--------|----------|
| Konstruksi | 1          | 9      | 3        |
| Desain     | 1/9        | 1      | 1/5      |
| Renovasi   | 1/3        | 5      | 1        |

### Matriks Perbandingan — Kriteria Material

|            | Konstruksi | Desain | Renovasi |
|------------|------------|--------|----------|
| Konstruksi | 1          | 3      | 5        |
| Desain     | 1/3        | 1      | 2        |
| Renovasi   | 1/5        | 1/2    | 1        |

### Matriks Perbandingan — Kriteria Rancangan

|            | Konstruksi | Desain | Renovasi |
|------------|------------|--------|----------|
| Konstruksi | 1          | 1      | 3        |
| Desain     | 1          | 1      | 3        |
| Renovasi   | 1/3        | 1/3    | 1        |

Setiap matriks dihitung bobot eigen vector-nya dengan langkah yang sama (normalisasi → rata-rata baris → uji konsistensi).

---

## Tahap C — Overall Composite Weight (Skor Akhir)

Gabungkan bobot kriteria dengan bobot alternatif tiap kriteria:

```
Skor_Alternatif = jumlah (Bobot_Kriteria[k] x Bobot_Alternatif[a][k])
```

Tabel perhitungan skor akhir:

| Kriteria      | Konstruksi | Desain | Renovasi | Bobot Kriteria |
|---------------|------------|--------|----------|----------------|
| Biaya         | 0.6370     | 0.1047 | 0.2583   | 0.2191         |
| Timeline      | 0.4545     | 0.0909 | 0.4545   | 0.1882         |
| Resource      | 0.6685     | 0.0743 | 0.2572   | 0.1538         |
| Material      | 0.6370     | 0.2583 | 0.1047   | 0.0714         |
| Rancangan     | 0.4286     | 0.4286 | 0.1429   | 0.3675         |
| **Skor Akhir**| **0.5201** | **0.2440** | **0.2840** | **1.0000** |

---

## Tahap D — Hasil Akhir dan Rekomendasi

### Ranking Alternatif

| Rank | Alternatif     | Skor   |
|------|----------------|--------|
| 1    | **Konstruksi** | 0.5201 |
| 2    | Renovasi       | 0.2840 |
| 3    | Desain         | 0.2440 |

### Ringkasan Konsistensi Seluruh Matriks

| Matriks          | Status       |
|------------------|--------------|
| Kriteria         | Konsisten    |
| Alt. Biaya       | Konsisten    |
| Alt. Timeline    | Konsisten    |
| Alt. Resource    | Konsisten    |
| Alt. Material    | Konsisten    |
| Alt. Rancangan   | Konsisten    |

Nilai eksak lambda max, CI, dan CR dicetak langsung oleh program saat dijalankan. Semua matriks memiliki CR <= 0.10 sehingga hasil dapat diterima.

---

## Kesimpulan

**Proyek yang mendapat PRIORITAS UTAMA adalah Konstruksi** dengan skor 0.5201.

Alasan:
- Konstruksi unggul di hampir semua kriteria utama, terutama Biaya, Resource, dan Material
- Kriteria paling berpengaruh adalah **Rancangan** (bobot 0.3675), diikuti **Biaya** (0.2191)
- Pada kriteria Rancangan, Konstruksi dan Desain memiliki bobot yang sama, namun Konstruksi unggul di kriteria lainnya
- Semua matriks perbandingan berpasangan **konsisten** (CR <= 0.10), sehingga hasil analisis dapat dipercaya

**Rekomendasi:** PT. Bangun Nusantara sebaiknya mengutamakan alokasi sumber daya (SDM, anggaran, material) untuk proyek **Konstruksi** sebelum mengerjakan jenis proyek lainnya.

---

## Cara Menjalankan

```bash
python ahp.py
```

Memerlukan library numpy. Install dengan:

```bash
pip install numpy
```

Program akan mencetak seluruh langkah perhitungan secara otomatis mulai dari matriks perbandingan, normalisasi, eigen vector, lambda max, CI, CR, hingga skor akhir dan ranking.

---

## Presentasi

Slide presentasi tersedia di:
https://docs.google.com/presentation/d/1KkspUJjvPGLP080MujL82clHJrsdFhmiQpawErOeApg/edit?slide=id.p3#slide=id.p3

---

## Struktur File

```
AHP/
├── ahp.py       # Implementasi metode AHP
└── README.md    # Dokumentasi ini
```

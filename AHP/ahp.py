"""
============================================================
  SISTEM PENUNJANG KEPUTUSAN - ANALYTICAL HIERARCHY PROCESS
  Studi Kasus: Penentuan Prioritas Proyek Konstruksi
  Referensi  : Kardila & Ranggadara (2020), JOINS Vol.5 No.1
============================================================

Skenario Studi Kasus:
  PT. Bangun Nusantara adalah perusahaan jasa arsitektur dan konstruksi
  yang sedang menangani banyak proyek secara bersamaan. Manajer proyek
  perlu menentukan proyek mana yang harus diprioritaskan terlebih dahulu
  berdasarkan beberapa kriteria dan tiga alternatif jenis proyek.

  KRITERIA  : Biaya, Timeline, Resource, Material, Rancangan
  ALTERNATIF: Konstruksi, Desain, Renovasi
"""

import numpy as np

# ─────────────────────────────────────────────
#  UTILITAS CETAK
# ─────────────────────────────────────────────

def cetak_judul(teks):
    baris = "=" * 62
    print(f"\n{baris}")
    print(f"  {teks}")
    print(baris)

def cetak_sub(teks):
    print(f"\n{'─'*62}")
    print(f"  ► {teks}")
    print(f"{'─'*62}")

def cetak_matriks(matriks, label_baris, label_kolom, judul=""):
    if judul:
        print(f"\n  {judul}")
    n_col = len(label_kolom)
    lebar = 12
    # Header
    header = f"  {'':18}" + "".join(f"{k:>{lebar}}" for k in label_kolom)
    print(header)
    print("  " + "-" * (18 + lebar * n_col))
    for i, baris in enumerate(label_baris):
        nilai = "".join(
            f"{matriks[i][j]:>{lebar}.4f}" for j in range(n_col)
        )
        print(f"  {baris:<18}{nilai}")

def cetak_vektor(label_list, nilai_list, judul=""):
    if judul:
        print(f"\n  {judul}")
    print(f"  {'Kriteria/Alternatif':<22} {'Nilai':>10}")
    print("  " + "-" * 34)
    for label, nilai in zip(label_list, nilai_list):
        print(f"  {label:<22} {nilai:>10.4f}")

# ─────────────────────────────────────────────
#  SKALA SAATY
# ─────────────────────────────────────────────

SKALA_SAATY = {
    1: "Sama penting",
    2: "Antara 1 dan 3",
    3: "Sedikit lebih penting",
    4: "Antara 3 dan 5",
    5: "Lebih penting",
    6: "Antara 5 dan 7",
    7: "Jelas lebih penting",
    8: "Antara 7 dan 9",
    9: "Mutlak lebih penting",
}

# Index Random Consistency (IR) berdasarkan Saaty
IR_TABLE = {1: 0.00, 2: 0.00, 3: 0.58, 4: 0.90, 5: 1.12,
            6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49}

# ─────────────────────────────────────────────
#  FUNGSI AHP
# ─────────────────────────────────────────────

def hitung_ahp(matriks, nama_elemen, label_jenis="Kriteria"):
    """
    Menghitung bobot prioritas, λmax, CI, CR dari sebuah matriks
    perbandingan berpasangan dan mencetak setiap langkahnya.
    """
    n = len(nama_elemen)
    matriks = np.array(matriks, dtype=float)

    # ── LANGKAH 1: Matriks perbandingan berpasangan ──────────────
    cetak_sub(f"LANGKAH 1 – Matriks Perbandingan Berpasangan ({label_jenis})")
    cetak_matriks(matriks, nama_elemen, nama_elemen)

    # ── LANGKAH 2: Jumlah tiap kolom ─────────────────────────────
    jumlah_kolom = matriks.sum(axis=0)
    cetak_sub(f"LANGKAH 2 – Jumlah Setiap Kolom")
    print(f"\n  {'Kriteria/Alt.':<22}", end="")
    for nama in nama_elemen:
        print(f"{nama:>12}", end="")
    print()
    print("  " + "-" * (22 + 12 * n))
    print(f"  {'Jumlah Kolom':<22}", end="")
    for j in jumlah_kolom:
        print(f"{j:>12.4f}", end="")
    print()

    # ── LANGKAH 3: Normalisasi matriks ───────────────────────────
    cetak_sub("LANGKAH 3 – Matriks Normalisasi (Setiap Elemen ÷ Jumlah Kolom)")
    matriks_norm = matriks / jumlah_kolom
    cetak_matriks(matriks_norm, nama_elemen, nama_elemen)

    # Verifikasi: setiap kolom harus berjumlah 1
    print(f"\n  Verifikasi jumlah kolom normalisasi:")
    print(f"  {'':22}", end="")
    for s in matriks_norm.sum(axis=0):
        print(f"{s:>12.4f}", end="")
    print()

    # ── LANGKAH 4: Eigen Vector (Priority Vector) ─────────────────
    cetak_sub("LANGKAH 4 – Eigen Vector / Bobot Prioritas (Rata-Rata Baris)")
    eigen_vector = matriks_norm.mean(axis=1)

    print(f"\n  Rumus: Eigen Vector[i] = Σ(baris ke-i) / n")
    print(f"\n  {'Elemen':<22} {'Perhitungan':>30} {'Bobot':>10}")
    print("  " + "-" * 64)
    for i, nama in enumerate(nama_elemen):
        total_baris = matriks_norm[i].sum()
        print(f"  {nama:<22} {total_baris:>10.4f} / {n}            "
              f"{eigen_vector[i]:>10.4f}")

    print(f"\n  Jumlah Bobot = {eigen_vector.sum():.4f}  (harus = 1.0000)")

    # ── LANGKAH 5: λmax ──────────────────────────────────────────
    cetak_sub("LANGKAH 5 – Menghitung λmax (Nilai Eigen Maksimum)")
    weighted_sum = matriks @ eigen_vector        # perkalian matriks × bobot
    rasio        = weighted_sum / eigen_vector   # vektor konsistensi
    lambda_max   = rasio.mean()

    print(f"\n  Rumus: λmax = rata-rata (Weighted Sum / Eigen Vector)\n")
    print(f"  {'Elemen':<22} {'Weighted Sum':>14} {'÷ Bobot':>10} {'Rasio':>10}")
    print("  " + "-" * 58)
    for i, nama in enumerate(nama_elemen):
        print(f"  {nama:<22} {weighted_sum[i]:>14.4f} {eigen_vector[i]:>10.4f} "
              f"{rasio[i]:>10.4f}")
    print(f"\n  λmax = Σ Rasio / n = {rasio.sum():.4f} / {n} = {lambda_max:.4f}")

    # ── LANGKAH 6: Consistency Index (CI) ────────────────────────
    cetak_sub("LANGKAH 6 – Consistency Index (CI)")
    CI = (lambda_max - n) / (n - 1)
    print(f"\n  Rumus : CI = (λmax − n) / (n − 1)")
    print(f"  CI    = ({lambda_max:.4f} − {n}) / ({n} − 1)")
    print(f"  CI    = {lambda_max - n:.4f} / {n - 1}")
    print(f"  CI    = {CI:.4f}")

    # ── LANGKAH 7: Consistency Ratio (CR) ────────────────────────
    cetak_sub("LANGKAH 7 – Consistency Ratio (CR)")
    IR = IR_TABLE.get(n, 1.49)
    CR = CI / IR if IR != 0 else 0
    print(f"\n  Rumus : CR = CI / IR")
    print(f"  IR    (n={n}) = {IR}")
    print(f"  CR    = {CI:.4f} / {IR}")
    print(f"  CR    = {CR:.4f}")
    if CR <= 0.10:
        print(f"\n  ✅  CR ≤ 0.10 → Matriks KONSISTEN (dapat diterima)")
    else:
        print(f"\n  ❌  CR > 0.10 → Matriks TIDAK KONSISTEN (perlu direvisi)")

    return eigen_vector, lambda_max, CI, CR


# ─────────────────────────────────────────────
#  MAIN: STUDI KASUS
# ─────────────────────────────────────────────

def main():
    cetak_judul("SISTEM PENUNJANG KEPUTUSAN – AHP")
    print("""
  Studi Kasus : PT. Bangun Nusantara – Prioritas Proyek
  Metode      : Analytical Hierarchy Process (AHP)
  Referensi   : Kardila & Ranggadara, JOINS Vol.5 No.1 (2020)

  Perusahaan memiliki banyak proyek yang harus dikerjakan secara
  bersamaan. Untuk mengalokasikan sumber daya secara optimal, manajer
  perlu menentukan jenis proyek mana (Konstruksi / Desain / Renovasi)
  yang diprioritaskan dengan mempertimbangkan lima kriteria utama.

  KRITERIA   : Biaya, Timeline, Resource, Material, Rancangan
  ALTERNATIF : Konstruksi, Desain, Renovasi
    """)

    # ══════════════════════════════════════════════════════════════
    #  TAHAP A – PEMBOBOTAN KRITERIA
    # ══════════════════════════════════════════════════════════════
    cetak_judul("TAHAP A – PEMBOBOTAN ANTAR KRITERIA")

    kriteria = ["Biaya", "Timeline", "Resource", "Material", "Rancangan"]

    # Matriks perbandingan berpasangan kriteria (sesuai jurnal Tabel 3)
    matriks_kriteria = [
        [1,   2,   1,   2,   1/2],
        [1/2, 1,   2,   3,   1/3],
        [1,   1/2, 1,   3,   1/3],
        [1/2, 1/3, 1/3, 1,   1/3],
        [2,   3,   3,   3,   1  ],
    ]

    print("""
  Penjelasan nilai perbandingan berpasangan (Skala Saaty):
  ┌─────────────────────────────────────────────────────┐
  │  1   = Kedua kriteria sama penting                  │
  │  3   = Sedikit lebih penting                        │
  │  5   = Lebih penting                                │
  │  7   = Jelas lebih penting                          │
  │  9   = Mutlak lebih penting                         │
  │  2,4,6,8 = Nilai antara dua perimbangan berdekatan  │
  │  1/n = Kebalikan dari nilai n                       │
  └─────────────────────────────────────────────────────┘

  Pertimbangan penilaian antar kriteria:
  • Rancangan dinilai paling penting karena menentukan kualitas proyek
  • Biaya dan Timeline sama pentingnya sebagai faktor kendali proyek
  • Material dinilai paling rendah karena dapat disesuaikan
    """)

    bobot_kriteria, lmax_k, ci_k, cr_k = hitung_ahp(
        matriks_kriteria, kriteria, "Kriteria"
    )

    # Rangking kriteria
    cetak_sub("RANGKING KRITERIA (Berdasarkan Bobot Prioritas)")
    urutan = np.argsort(bobot_kriteria)[::-1]
    print(f"\n  {'Rank':<6} {'Kriteria':<18} {'Bobot':>10}  {'Bar'}")
    print("  " + "-" * 54)
    for rank, idx in enumerate(urutan, 1):
        bar = "█" * int(bobot_kriteria[idx] * 40)
        print(f"  {rank:<6} {kriteria[idx]:<18} {bobot_kriteria[idx]:>10.4f}  {bar}")

    # ══════════════════════════════════════════════════════════════
    #  TAHAP B – PEMBOBOTAN ALTERNATIF PER KRITERIA
    # ══════════════════════════════════════════════════════════════
    cetak_judul("TAHAP B – PEMBOBOTAN ALTERNATIF PER KRITERIA")

    alternatif = ["Konstruksi", "Desain", "Renovasi"]

    # Matriks perbandingan berpasangan alternatif untuk setiap kriteria
    # (sesuai nilai eigen vector pada Tabel 5 jurnal)
    matriks_alternatif = {
        "Biaya": [
            [1,   5,   3  ],
            [1/5, 1,   1/3],
            [1/3, 3,   1  ],
        ],
        "Timeline": [
            [1,   5,   1  ],
            [1/5, 1,   1/5],
            [1,   5,   1  ],
        ],
        "Resource": [
            [1,   9,   3  ],
            [1/9, 1,   1/5],
            [1/3, 5,   1  ],
        ],
        "Material": [
            [1,   3,   5  ],
            [1/3, 1,   2  ],
            [1/5, 1/2, 1  ],
        ],
        "Rancangan": [
            [1,   1,   3  ],
            [1,   1,   3  ],
            [1/3, 1/3, 1  ],
        ],
    }

    bobot_alternatif = {}

    for kr in kriteria:
        cetak_judul(f"  Kriteria: {kr.upper()}")
        print(f"\n  Membandingkan alternatif berdasarkan kriteria '{kr}':")

        bobot, lmax, ci, cr = hitung_ahp(
            matriks_alternatif[kr], alternatif, f"Alt. – {kr}"
        )
        bobot_alternatif[kr] = bobot

    # ══════════════════════════════════════════════════════════════
    #  TAHAP C – OVERALL COMPOSITE WEIGHT
    # ══════════════════════════════════════════════════════════════
    cetak_judul("TAHAP C – OVERALL COMPOSITE WEIGHT (SKOR AKHIR)")

    print("""
  Rumus:
    Skor_Alternatif = Σ (Bobot_Kriteria[k] × Bobot_Alternatif[a][k])
    untuk setiap kriteria k
    """)

    # Susun matriks bobot alternatif: baris=kriteria, kolom=alternatif
    matriks_bobot_alt = np.array([bobot_alternatif[k] for k in kriteria])

    # Skor akhir = dot product bobot_kriteria dan matriks_bobot_alt
    skor_akhir = bobot_kriteria @ matriks_bobot_alt

    # Tampilkan tabel rinci
    print(f"  {'':22}", end="")
    for alt in alternatif:
        print(f"{alt:>14}", end="")
    print(f"  {'Bobot':>10}")
    print("  " + "-" * (22 + 14 * len(alternatif) + 12))

    for i, kr in enumerate(kriteria):
        print(f"  {kr:<22}", end="")
        for j in range(len(alternatif)):
            print(f"{matriks_bobot_alt[i][j]:>14.4f}", end="")
        print(f"  {bobot_kriteria[i]:>10.4f}")

    print("  " + "-" * (22 + 14 * len(alternatif) + 12))
    print(f"  {'Skor Akhir':<22}", end="")
    for s in skor_akhir:
        print(f"{s:>14.4f}", end="")
    print()
    print(f"  {'Total':<22}", end="")
    print(f"{'':>{14*len(alternatif)}}   {skor_akhir.sum():>9.4f}")

    # ══════════════════════════════════════════════════════════════
    #  TAHAP D – HASIL AKHIR & REKOMENDASI
    # ══════════════════════════════════════════════════════════════
    cetak_judul("TAHAP D – HASIL AKHIR & REKOMENDASI")

    urutan_alt = np.argsort(skor_akhir)[::-1]

    print(f"\n  {'Rank':<6} {'Alternatif':<16} {'Skor':>10}  {'Bar'}")
    print("  " + "-" * 56)
    for rank, idx in enumerate(urutan_alt, 1):
        bar = "█" * int(skor_akhir[idx] * 50)
        ket = " ◄ PRIORITAS UTAMA" if rank == 1 else ""
        print(f"  {rank:<6} {alternatif[idx]:<16} {skor_akhir[idx]:>10.4f}  {bar}{ket}")

    best_idx  = urutan_alt[0]
    best_alt  = alternatif[best_idx]
    best_skor = skor_akhir[best_idx]

    print(f"""
  ╔══════════════════════════════════════════════════════════╗
  ║  KESIMPULAN                                              ║
  ║                                                          ║
  ║  Berdasarkan analisis AHP dengan 5 kriteria dan 3        ║
  ║  alternatif, proyek yang mendapatkan PRIORITAS UTAMA     ║
  ║  adalah:                                                 ║
  ║                                                          ║
  ║      ➤  {best_alt:<20} (Skor = {best_skor:.4f})          ║
  ║                                                          ║
  ║  Kriteria yang paling berpengaruh adalah RANCANGAN       ║
  ║  (bobot {bobot_kriteria[4]:.4f}), diikuti BIAYA ({bobot_kriteria[0]:.4f}).   ║
  ║                                                          ║
  ║  Rekomendasi: PT. Bangun Nusantara sebaiknya             ║
  ║  mengutamakan alokasi sumber daya (SDM, anggaran,        ║
  ║  material) untuk proyek {best_alt:<20}  ║
  ║  sebelum mengerjakan jenis proyek lainnya.               ║
  ╚══════════════════════════════════════════════════════════╝
    """)

    # ── Ringkasan seluruh nilai CI & CR ──────────────────────────
    cetak_sub("RINGKASAN KONSISTENSI SELURUH MATRIKS")
    print(f"\n  {'Matriks':<26} {'λmax':>8} {'CI':>8} {'CR':>8}  {'Status'}")
    print("  " + "-" * 62)

    semua_matriks = {"Kriteria": (matriks_kriteria, kriteria)}
    for kr in kriteria:
        semua_matriks[f"Alt. – {kr}"] = (matriks_alternatif[kr], alternatif)

    for nama, (mat, elemen) in semua_matriks.items():
        mat_np = np.array(mat, dtype=float)
        n      = len(elemen)
        jk     = mat_np.sum(axis=0)
        norm   = mat_np / jk
        ev     = norm.mean(axis=1)
        ws     = mat_np @ ev
        lmax   = (ws / ev).mean()
        ci_val = (lmax - n) / (n - 1)
        ir     = IR_TABLE.get(n, 1.49)
        cr_val = ci_val / ir if ir != 0 else 0
        status = "✅ Konsisten" if cr_val <= 0.10 else "❌ Tidak Konsisten"
        print(f"  {nama:<26} {lmax:>8.4f} {ci_val:>8.4f} {cr_val:>8.4f}  {status}")

    print(f"\n{'='*62}")
    print("  Selesai. Semua matriks telah dianalisis.")
    print(f"{'='*62}\n")


if __name__ == "__main__":
    main()
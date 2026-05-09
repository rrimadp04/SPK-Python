import math

# ============================================================
# PROGRAM TOPSIS - PEMILIHAN PENERIMA BEASISWA
# (Sesuai Jurnal yang Kamu Lampirkan)
# ============================================================

# ─────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────

alternatif = ["A1", "A2", "A3", "A4", "A5"]

kriteria = [
    "Penghasilan Ortu",
    "Tanggungan",
    "IPK",
    "Semester",
    "Usia"
]

# Bobot dari jurnal
bobot = [5, 4, 5, 3, 2]

# Tipe kriteria dari jurnal
tipe = ["cost", "benefit", "benefit", "benefit", "cost"]

# Matriks keputusan (disesuaikan dengan studi kasus jurnal)
matriks = [
    [5, 3, 3.2, 4, 20],
    [4, 2, 3.5, 5, 21],
    [3, 4, 3.8, 6, 19],
    [2, 5, 3.6, 6, 18],
    [1, 3, 3.9, 7, 22],
]

n_alt = len(alternatif)
n_kri = len(kriteria)

# ─────────────────────────────────────────────
# FUNGSI CETAK TABEL
# ─────────────────────────────────────────────
def cetak_tabel(judul, data):
    print("\n" + "="*85)
    print(f"{judul:^85}")
    print("="*85)

    print(f"{'Alternatif':<15}", end="")
    for k in kriteria:
        print(f"{k:>14}", end="")
    print()
    print("-"*85)

    for i in range(n_alt):
        print(f"{alternatif[i]:<15}", end="")
        for val in data[i]:
            print(f"{val:>14.4f}", end="")
        print()

    print("="*85)

# ─────────────────────────────────────────────
# LANGKAH 1
# ─────────────────────────────────────────────
print("\n" + "█"*85)
print("LANGKAH 1: MATRIKS KEPUTUSAN".center(85))
print("█"*85)

print("""
Matriks keputusan berisi data awal calon penerima beasiswa
berdasarkan kriteria yang ditentukan dalam jurnal.
""")

cetak_tabel("DATA AWAL", matriks)

# ─────────────────────────────────────────────
# LANGKAH 2: NORMALISASI
# ─────────────────────────────────────────────
print("\n" + "─"*85)
print("LANGKAH 2: NORMALISASI".center(85))
print("─"*85)

print("""
Normalisasi dilakukan untuk menyamakan skala setiap kriteria
agar dapat dibandingkan secara adil.
""")

akar = []
for j in range(n_kri):
    total = sum(matriks[i][j]**2 for i in range(n_alt))
    akar_val = math.sqrt(total)
    akar.append(akar_val)
    print(f"{kriteria[j]:<25}: {akar_val:.4f}")

matriks_norm = []
for i in range(n_alt):
    row = []
    for j in range(n_kri):
        row.append(matriks[i][j] / akar[j])
    matriks_norm.append(row)

cetak_tabel("MATRIKS NORMALISASI", matriks_norm)

# ─────────────────────────────────────────────
# LANGKAH 3: TERBOBOT
# ─────────────────────────────────────────────
print("\n" + "─"*85)
print("LANGKAH 3: NORMALISASI TERBOBOT".center(85))
print("─"*85)

print("""
Nilai normalisasi dikalikan dengan bobot masing-masing kriteria
untuk menunjukkan tingkat kepentingannya.
""")

matriks_bobot = []
for i in range(n_alt):
    row = []
    for j in range(n_kri):
        row.append(matriks_norm[i][j] * bobot[j])
    matriks_bobot.append(row)

cetak_tabel("MATRIKS TERBOBOT", matriks_bobot)

# ─────────────────────────────────────────────
# LANGKAH 4: SOLUSI IDEAL
# ─────────────────────────────────────────────
print("\n" + "─"*85)
print("LANGKAH 4: SOLUSI IDEAL".center(85))
print("─"*85)

print("""
Menentukan solusi ideal positif (terbaik) dan negatif (terburuk)
berdasarkan tipe kriteria (benefit atau cost).
""")

A_plus = []
A_minus = []

for j in range(n_kri):
    kolom = [matriks_bobot[i][j] for i in range(n_alt)]

    if tipe[j] == "benefit":
        A_plus.append(max(kolom))
        A_minus.append(min(kolom))
    else:
        A_plus.append(min(kolom))
        A_minus.append(max(kolom))

print("\nA+ (Ideal Positif):")
for i in range(n_kri):
    print(f"{kriteria[i]:<25}: {A_plus[i]:.4f}")

print("\nA- (Ideal Negatif):")
for i in range(n_kri):
    print(f"{kriteria[i]:<25}: {A_minus[i]:.4f}")

# ─────────────────────────────────────────────
# LANGKAH 5: JARAK
# ─────────────────────────────────────────────
print("\n" + "─"*85)
print("LANGKAH 5: JARAK KE SOLUSI IDEAL".center(85))
print("─"*85)

D_plus = []
D_minus = []

print(f"\n{'Alternatif':<15}{'D+':>15}{'D-':>15}")
print("-"*45)

for i in range(n_alt):
    dp = math.sqrt(sum((matriks_bobot[i][j] - A_plus[j])**2 for j in range(n_kri)))
    dm = math.sqrt(sum((matriks_bobot[i][j] - A_minus[j])**2 for j in range(n_kri)))

    D_plus.append(dp)
    D_minus.append(dm)

    print(f"{alternatif[i]:<15}{dp:>15.6f}{dm:>15.6f}")

# ─────────────────────────────────────────────
# LANGKAH 6: NILAI PREFERENSI
# ─────────────────────────────────────────────
print("\n" + "─"*85)
print("LANGKAH 6: NILAI PREFERENSI".center(85))
print("─"*85)

C_plus = []

print(f"\n{'Alternatif':<15}{'Nilai C+':>15}")
print("-"*30)

for i in range(n_alt):
    c = D_minus[i] / (D_plus[i] + D_minus[i])
    C_plus.append(c)
    print(f"{alternatif[i]:<15}{c:>15.6f}")

# ─────────────────────────────────────────────
# LANGKAH 7: RANKING
# ─────────────────────────────────────────────
print("\n" + "─"*85)
print("LANGKAH 7: RANKING".center(85))
print("─"*85)

hasil = sorted(zip(alternatif, C_plus), key=lambda x: x[1], reverse=True)

print(f"\n{'Rank':<6}{'Alternatif':<15}{'Nilai':>10}")
print("-"*35)

for i, (nama, nilai) in enumerate(hasil, 1):
    tanda = "🏆" if i == 1 else ""
    print(f"{i:<6}{nama:<15}{nilai:>10.6f} {tanda}")

# ─────────────────────────────────────────────
# KESIMPULAN
# ─────────────────────────────────────────────
print("\n" + "█"*85)
print("KESIMPULAN".center(85))
print("█"*85)

print(f"""
Alternatif terbaik berdasarkan metode TOPSIS adalah {hasil[0][0]}
dengan nilai preferensi sebesar {hasil[0][1]:.6f}.

Alternatif tersebut merupakan yang paling mendekati solusi ideal positif
dan paling jauh dari solusi ideal negatif.
""")
import pandas as pd

# =====================================================
# IMPLEMENTASI PROFILE MATCHING
# KASUS : PEMILIHAN KARYAWAN TERBAIK
# =====================================================

print("="*60)
print("SISTEM PENDUKUNG KEPUTUSAN")
print("METODE PROFILE MATCHING")
print("KASUS : PEMILIHAN KARYAWAN TERBAIK")
print("="*60)

# =====================================================
# 1. INPUT KRITERIA
# =====================================================

print("\n1. INPUT KRITERIA")
print("-"*60)

n_kriteria = int(input("Masukkan jumlah kriteria: "))

kriteria_list = []
for i in range(n_kriteria):
    k = input(f"  Nama kriteria ke-{i+1}: ")
    kriteria_list.append(k)

print("\nKriteria yang dimasukkan:", kriteria_list)

# =====================================================
# 2. INPUT CORE FACTOR & SECONDARY FACTOR
# =====================================================

print("\n2. TENTUKAN CORE FACTOR DAN SECONDARY FACTOR")
print("-"*60)

print("Kriteria yang tersedia:")
for i, k in enumerate(kriteria_list):
    print(f"  {i+1}. {k}")

core_factor = []
secondary_factor = []

for k in kriteria_list:
    tipe = input(f"  [{k}] Masukkan tipe (CF/SF): ").strip().upper()
    if tipe == "CF":
        core_factor.append(k)
    else:
        secondary_factor.append(k)

print("\nCore Factor    :", core_factor)
print("Secondary Factor:", secondary_factor)

# =====================================================
# 3. INPUT BOBOT CF DAN SF
# =====================================================

print("\n3. INPUT BOBOT CF DAN SF")
print("-"*60)

bobot_cf = float(input("Masukkan bobot Core Factor (contoh 0.6): "))
bobot_sf = float(input("Masukkan bobot Secondary Factor (contoh 0.4): "))

print(f"\nBobot CF = {bobot_cf*100:.0f}%")
print(f"Bobot SF = {bobot_sf*100:.0f}%")

# =====================================================
# 4. INPUT DATA KARYAWAN
# =====================================================

print("\n4. INPUT DATA KARYAWAN")
print("-"*60)

n_karyawan = int(input("Masukkan jumlah karyawan: "))

data = {'Nama': []}
for k in kriteria_list:
    data[k] = []

for i in range(n_karyawan):
    print(f"\nInput data untuk karyawan ke-{i+1}:")
    nama = input("  Nama karyawan: ")
    data['Nama'].append(nama)
    for k in kriteria_list:
        nilai = int(input(f"  Masukkan nilai untuk {k} (1-7): "))
        data[k].append(nilai)

df = pd.DataFrame(data)

print("\nData Karyawan:")
print(df)

# =====================================================
# 5. INPUT PROFIL TARGET
# =====================================================

print("\n5. INPUT PROFIL TARGET")
print("-"*60)

target = {}
for k in kriteria_list:
    nilai = int(input(f"  Nilai target untuk {k} (1-7): "))
    target[k] = nilai

print("\nProfil Target:")
for k, v in target.items():
    print(f"  {k} = {v}")

# =====================================================
# 6. TABEL BOBOT GAP
# =====================================================

print("\n6. TABEL BOBOT GAP")
print("-"*60)

bobot_gap = {
    0:  5.0,
    1:  4.5,
   -1:  4.0,
    2:  3.5,
   -2:  3.0,
    3:  2.5,
   -3:  2.0,
    4:  1.5,
   -4:  1.0,
}

for gap, bobot in bobot_gap.items():
    print(f"  GAP {gap:>2} = Bobot {bobot}")

print("\nPenjelasan: Semakin kecil GAP maka bobot semakin besar.")

# =====================================================
# 7. HITUNG GAP
# =====================================================

print("\n7. PERHITUNGAN GAP")
print("-"*60)
print("Rumus: GAP = Nilai Karyawan - Nilai Target\n")

gap_cols = []
for k in kriteria_list:
    col = 'GAP_' + k
    df[col] = df[k] - target[k]
    gap_cols.append(col)

print(df[['Nama'] + gap_cols])

# =====================================================
# 8. KONVERSI GAP KE BOBOT
# =====================================================

print("\n8. KONVERSI GAP MENJADI BOBOT")
print("-"*60)

bobot_cols = []
for k in kriteria_list:
    gap_col   = 'GAP_' + k
    bobot_col = 'Bobot_' + k
    df[bobot_col] = df[gap_col].map(bobot_gap)
    bobot_cols.append(bobot_col)

print(df[['Nama'] + bobot_cols])

# =====================================================
# 9. HITUNG CORE FACTOR
# =====================================================

print("\n9. PERHITUNGAN CORE FACTOR")
print("-"*60)
print("Rumus: CF = Total Bobot Core Factor / Jumlah Core Factor\n")

cf_cols = ['Bobot_' + k for k in core_factor]
df['CF'] = df[cf_cols].mean(axis=1)

print(df[['Nama', 'CF']])

# =====================================================
# 10. HITUNG SECONDARY FACTOR
# =====================================================

print("\n10. PERHITUNGAN SECONDARY FACTOR")
print("-"*60)
print("Rumus: SF = Total Bobot Secondary Factor / Jumlah Secondary Factor\n")

sf_cols = ['Bobot_' + k for k in secondary_factor]
df['SF'] = df[sf_cols].mean(axis=1)

print(df[['Nama', 'SF']])

# =====================================================
# 11. HITUNG NILAI AKHIR
# =====================================================

print("\n11. PERHITUNGAN NILAI AKHIR")
print("-"*60)
print(f"Bobot CF = {bobot_cf*100:.0f}%")
print(f"Bobot SF = {bobot_sf*100:.0f}%")
print(f"Rumus: Nilai Akhir = ({bobot_cf} × CF) + ({bobot_sf} × SF)\n")

df['Nilai_Akhir'] = (bobot_cf * df['CF']) + (bobot_sf * df['SF'])

print(df[['Nama', 'Nilai_Akhir']])

# =====================================================
# 12. RANKING
# =====================================================

print("\n12. HASIL RANKING")
print("-"*60)

ranking = df.sort_values(by='Nilai_Akhir', ascending=False).reset_index(drop=True)
ranking.index = range(1, len(ranking) + 1)

print(ranking[['Nama', 'CF', 'SF', 'Nilai_Akhir']])

# =====================================================
# 13. KESIMPULAN
# =====================================================

print("\n13. KESIMPULAN")
print("-"*60)

terbaik = ranking.iloc[0]
print(f"Karyawan terbaik adalah : {terbaik['Nama']}")
print(f"Dengan nilai akhir      : {terbaik['Nilai_Akhir']:.4f}")
print("\nKarena memiliki nilai yang paling mendekati profil target.")
print("="*60)
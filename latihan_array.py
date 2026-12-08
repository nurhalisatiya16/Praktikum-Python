import numpy as np

# -------------------------------------------------------------
# FUNGSI AKTIVITAS
# -------------------------------------------------------------
def catat_bolos(data_bolos, index_mhs, jumlah=1):
    data_bolos[index_mhs] += jumlah
    

def gunakan_kuota(data_kuota, index_mhs, pemakaian_gb):
    data_kuota[index_mhs] -= pemakaian_gb


# -------------------------------------------------------------
# INISIALISASI DATA
# -------------------------------------------------------------
JUMLAH_MHS = 5
# 0,1,2,3,4

# 1. KASUS NYATA np.zeros: Rekap Pelanggaran / Absen Bolos
catatan_bolos = np.zeros(JUMLAH_MHS, dtype=int)


# 2. KASUS NYATA np.ones: Jatah Kuota Internet Kampus
kuota_gb = np.ones(JUMLAH_MHS, dtype=int) * 10

print("=== KONDISI AWAL SEMESTER ===")

print("Data Bolos Mhs 0 sampai 4 :", catatan_bolos)
print("Data Kuota Mhs 0 sampai 4 :", kuota_gb)

# -------------------------------------------------------------
# SIMULASI AKTIVITAS KAMPUS BERJALAN
# -------------------------------------------------------------

# Aktivitas A: Mahasiswa indeks ke-2 bolos kuliah
#catat bolos 
catat_bolos(catatan_bolos, 2)

# Aktivitas B: Mahasiswa indeks ke-0 memakai kuota 3 GB untuk download materi
gunakan_kuota(kuota_gb, 0,3)

# Aktivitas C: Mahasiswa indeks ke-2 bolos lagi
catat_bolos(catatan_bolos, 2)
catat_bolos(catatan_bolos, 2)
catat_bolos(catatan_bolos, 0)

print("\n=== KONDISI SETELAH BEBERAPA MINGGU ===")
print("Data Bolos Terkini :", catatan_bolos)
print("Sisa Kuota Terkini :", kuota_gb)
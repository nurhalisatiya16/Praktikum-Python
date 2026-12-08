import pandas as pd
import numpy as np

df = pd.DataFrame({
    'Cabang': ['Jakarta', 'Jakarta', 'Jakarta', 'Surabaya', 'Surabaya', 'Bandung', ' '],
    'Kategori': ['Elektronik', 'Elektronik', 'Fashion', 'Elektronik', 'Fashion', 'Fashion', 'Fashion'],
    'Penjualan': [1200, 800, 300, 1500, 400, 700, 1000]
})

print("Data Awal")
print(df)
print("==========================")

# Cleansing
df = df.replace(r'^\s*$', np.nan, regex=True)

# 1. Named Aggregation per Cabang
ringkasan = df.groupby('Cabang').agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean'),
    transaksi_unik=('Kategori', 'nunique')
).reset_index()

print("\n=== Ringkasan Berdasarkan Cabang ===")
print(ringkasan)

# 2. Group berdasarkan Cabang + Kategori
ringkasan_kategori = df.groupby(['Cabang', 'Kategori']).agg(
    total_omset=('Penjualan', 'sum'),
    rata_rata=('Penjualan', 'mean')
).reset_index()

print("\n=== Ringkasan Berdasarkan Cabang dan Kategori ===")
print(ringkasan_kategori)
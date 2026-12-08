"""
ANN SEDERHANA: PREDIKSI KELULUSAN MAHASISWA

Input  : Jam belajar per hari dan persentase kehadiran
Output : Lulus (1) atau Tidak Lulus (0)

Jaringan:
2 Input -> 3 Hidden Neuron -> 1 Output

Library:
pip install numpy
"""

import numpy as np

# Mengatur angka acak agar hasil selalu sama
np.random.seed(1)

# 1. DATA MAHASISWA
# Format: [jam belajar, persentase kehadiran]

data = np.array([
    [1, 50],
    [2, 60],
    [2, 85],
    [3, 55],
    [4, 60],
    [5, 75],
    [6, 90],
    [7, 80],
    [8, 95],
    [5, 95]
], dtype=float)

# Label kelulusan
# 0 = Tidak Lulus
# 1 = Lulus

y = np.array([
    [0], [0], [0], [0], [0],
    [1], [1], [1], [1], [1]
], dtype=float)

# 2. NORMALISASI DATA

def skala(x):
    return x / np.array([10.0, 100.0])

X = skala(data)

# 3. MEMBUAT BOBOT DAN BIAS

W1 = np.random.randn(2, 3)
b1 = np.zeros((1, 3))

W2 = np.random.randn(3, 1)
b2 = np.zeros((1, 1))

# 4. FUNGSI AKTIVASI SIGMOID

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# 5. FORWARD PROPAGATION

def maju(X):
    a1 = sigmoid(X @ W1 + b1)
    a2 = sigmoid(a1 @ W2 + b2)

    return a1, a2

# 6. PROSES PELATIHAN

lr = 1.0

print("=== PROSES PELATIHAN ANN ===")

for epoch in range(3001):

    a1, a2 = maju(X)

    loss = np.mean((a2 - y) ** 2)

    if epoch % 500 == 0:
        akurasi = np.mean((a2 > 0.5) == y) * 100

        print(
            f"Epoch {epoch:>4} | "
            f"Loss {loss:.4f} | "
            f"Akurasi {akurasi:.0f}%"
        )

    # BACKPROPAGATION

    d2 = (a2 - y) * a2 * (1 - a2)

    d1 = (d2 @ W2.T) * a1 * (1 - a1)

    W2 -= lr * a1.T @ d2 / len(X)
    b2 -= lr * d2.mean(axis=0, keepdims=True)

    W1 -= lr * X.T @ d1 / len(X)
    b1 -= lr * d1.mean(axis=0, keepdims=True)

# 7. PENGUJIAN MAHASISWA BARU

print("\n=== PREDIKSI KELULUSAN MAHASISWA ===")

baru = np.array([
    [6, 70],
    [2, 90],
    [4.5, 80],
    [1, 40]
])

_, p = maju(skala(baru))

# 8. MENAMPILKAN HASIL PREDIKSI

for (belajar, hadir), peluang in zip(baru, p[:, 0]):

    hasil = "LULUS" if peluang > 0.5 else "TIDAK LULUS"

    print(
        f"Belajar {belajar:>3} jam, "
        f"Hadir {hadir:.0f}% -> "
        f"Peluang lulus {peluang:.2f} -> "
        f"{hasil}"
    )

print("\n=== PROGRAM SELESAI ===")

# 1. Fakta Awal
fakta = {"kipas_tidak_berputar", "lampu_menyala"}

# 2. Basis Pengetahuan (Array/List)
aturan = [
    ({"kipas_tidak_berputar", "lampu_menyala"}, "motor_bermasalah"),
    ({"motor_bermasalah"}, "perlu_memperbaiki_motor"),
    ({"kipas_berisik", "putaran_lambat"}, "baling_baling_bermasalah"),
    ({"baling_baling_bermasalah"}, "perlu_membersihkan_baling_baling")
]

print("Fakta Awal:", fakta)

# 3. Mesin Inferensi
ada_fakta_baru = True
langkah = 1

while ada_fakta_baru:
    print("\n=== LOOPING WHILE ===")
    ada_fakta_baru = False

    for kondisi, kesimpulan in aturan:
        print("\n=== LOOPING FOR ===")
        print("Memeriksa:", kondisi)

        if kondisi.issubset(fakta) and kesimpulan not in fakta:
            fakta.add(kesimpulan)
            print("Fakta baru:", kesimpulan)

            ada_fakta_baru = True
            langkah += 1
        else:
            print("Kondisi tidak terpenuhi")

# 4. Hasil Akhir
print("\nFakta Akhir:")
for data in fakta:
    print("-", data)

# 5. Kesimpulan
if "motor_bermasalah" in fakta:
    print("\nKesimpulan: Motor kipas bermasalah.")
elif "baling_baling_bermasalah" in fakta:
    print("\nKesimpulan: Baling-baling bermasalah.")
else:
    print("\nKesimpulan: Kerusakan belum diketahui.")

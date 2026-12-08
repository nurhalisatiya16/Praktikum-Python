fakta = {"demam_tinggi", "nyeri_otot", "bintik_merah"}
fakta_awal = set(fakta)

aturan = [
    ({"demam_tinggi", "nyeri_otot"}, "gejala_infeksi_virus"),
    ({"gejala_infeksi_virus", "bintik_merah"}, "dugaan_demam_berdarah"),
    ({"dugaan_demam_berdarah"}, "perlu_cek_trombosit"),
]

print("Fakta Awal:", fakta_awal)

ada_fakta_baru = True
putaran = 1
while ada_fakta_baru:
    ada_fakta_baru = False
    loop = 1
    for kondisi, kesimpulan in aturan:
        if putaran == 1:
            print("looping ke", loop)
            loop += 1
        if kondisi.issubset(fakta) and kesimpulan not in fakta:
            fakta.add(kesimpulan)
            print(" fakta baru:", kesimpulan)
            ada_fakta_baru = True
    putaran += 1

print("\nKesimpulan Akhir:", fakta - fakta_awal)
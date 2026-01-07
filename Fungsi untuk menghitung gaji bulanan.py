# Fungsi untuk menghitung gaji bulanan
def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0

    for i in range(hari_kerja):
        if jam_kerja_per_hari > 8:
            jam_normal = 8
            jam_lembur = jam_kerja_per_hari - 8
            gaji_harian = (jam_normal * tarif_per_jam) + (jam_lembur * tarif_per_jam * 1.5)
        else:
            gaji_harian = jam_kerja_per_hari * tarif_per_jam

        total_gaji += gaji_harian

    return total_gaji


# Program utama
tarif = int(input("Masukkan tarif gaji per jam: "))
jam_per_hari = int(input("Masukkan jam kerja per hari: "))
hari_kerja = int(input("Masukkan jumlah hari kerja dalam sebulan: "))

total = hitung_gaji(tarif, jam_per_hari, hari_kerja)

print("\nTotal gaji bulanan: Rp", total)

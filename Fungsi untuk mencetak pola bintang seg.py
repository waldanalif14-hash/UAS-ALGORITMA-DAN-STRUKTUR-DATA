# Fungsi untuk mencetak pola bintang segitiga
def cetak_pola(baris):
    for i in range(baris):
        for j in range(i, baris):
            print(' ', end=' ')
        for j in range(i):
            print('*', end=' ')
        for j in range(i + 1):
            print('*', end=' ')
        print()

# Program utama
n = int(input("Masukkan jumlah baris: "))
cetak_pola(n)

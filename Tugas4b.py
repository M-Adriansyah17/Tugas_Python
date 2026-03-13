maks = 4
for i in range(1, maks + 1):
    jumlah_bintang = (2 * i) - 1        
    spasi = "  " * (maks - i)           
    print(spasi + "* " * jumlah_bintang)

for i in range(maks - 1, 0, -1):
    jumlah_bintang = (2 * i) - 1
    spasi = "  " * (maks - i)
    print(spasi + "* " * jumlah_bintang)
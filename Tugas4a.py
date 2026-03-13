lebar  = 20  
tinggi = 4  
for baris in range(1, tinggi + 1):
    if baris == 1 or baris == tinggi:
        print("*" * lebar)
    else:
        print("*" + " " * (lebar - 2) + "*")
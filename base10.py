# tebak angka menggunakan
# 1. White True
# 2. Conditional
# 3. Break & Continue

import os,time,random

while True:
    print("Tebak Angka!")
    print("-- Rules --")
    print("Kekurangan! ketika angka terlalu sedikit dari target")
    print("Kelebihan! ketika angka terlalu banyak dari target")
    print("-- Rule --")
    print("1. Main")
    print("2 Keluar")
    cois = int(input("= "))
    if cois == 1:
        print("Lets Play!")
        tebak = random.randint(1,100)
        while True:
            masuk = int(input("Tebak angkanya!!! = "))
            if masuk == tebak:
                print("yeyeyeyeyye ketebak")
                print("angkanya adalah =",tebak)
                break

                elif masuk < tebak:
                print("tambahin lagi!")

                elif masuk > tebak:
                print("kurang lagi!")
            # Jika masuk kurang dari tebak, outputnya "tambahin lagi!"
            # Jika masuk lebih dari tebak, outputnya "kurang lagi!"
            

    elif cois == 2:
        print("KYS")
        break
    else:
        print("Salah input bruh")

# Tebak Angka Akan Berakhir Ketikan Pengguna Gagal 5 kali atau nebak dari 5 lgi jika iya maka akan selesai,kesempatanya 5x
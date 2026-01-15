def persegi(sisi):
    luas = sisi * sisi
    keliling = 4 * sisi
    return luas, keliling

def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

def segitiga(alas, tinggi, sisi1, sisi2, sisi3):
    luas = 0.5 * alas * tinggi
    keliling = sisi1 + sisi2 + sisi3
    return luas, keliling

def lingkaran(jari):
    luas = 3.14 * jari * jari
    keliling = 2 * 3.14 * jari
    return luas, keliling

# mulai

print("**Hitung Bangun Datar **")
nama = input("Masukkan nama Anda: ")
print(f"Halo, {nama}")

bangun_datar = ["Persegi", "Persegi Panjang", "Segitiga", "Lingkaran"]

while True:
    print("\nDaftar Bangun Datar:")
    for i in range(len(bangun_datar)):
        print(f"{i+1}. {bangun_datar[i]}")

    pilih = int(input("Pilih bangun datar (1-4): "))

    if pilih == 1:
        sisi = float(input("Masukkan sisi: "))
        luas, keliling = persegi(sisi)

    elif pilih == 2:
        panjang = float(input("Masukkan panjang: "))
        lebar = float(input("Masukkan lebar: "))
        luas, keliling = persegi_panjang(panjang, lebar)

    elif pilih == 3:
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        s1 = float(input("Masukkan sisi 1: "))
        s2 = float(input("Masukkan sisi 2: "))
        s3 = float(input("Masukkan sisi 3: "))
        luas, keliling = segitiga(alas, tinggi, s1, s2, s3)

    elif pilih == 4:
        jari = float(input("Masukkan jari-jari: "))
        luas, keliling = lingkaran(jari)

    else:
        print("Pilihan tidak valid!")
        continue

    print(f"Luas     : {luas}")
    print(f"Keliling : {keliling}")

    loop = input("Hitung lagi? (y/n): ")
    if loop.lower() != "y":
        print("\nTerima kasih telah menggunakan aplikasi ini")
        break

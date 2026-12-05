import math

def luas_lingkaran(r):
    return math.pi * r ** 2

jari_jari = float(input("Masukkan jari-jari: "))

hasil = luas_lingkaran(jari_jari)

print("Luas lingkaran =", hasil)

# luas persegi panjang

def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))

hasil = luas_persegi_panjang(panjang, lebar)

print("Luas persegi panjang =", hasil)

# volume balok

def volume_balok(panjang, lebar, tinggi):
    return panjang * lebar * tinggi

panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))
tinggi = float(input("Masukkan tinggi: "))

hasil = volume_balok(panjang, lebar, tinggi)

print("Volume balok =", hasil)

# luas lingkaran

def luas_lingkaran(r):
    return math.pi * r ** 2

jari_jari = float(input("Masukkan jari-jari: "))

hasil = luas_lingkaran(jari_jari)

print("Luas lingkaran =", hasil)

# volume bola

def volume_bola(r):
    return (4 / 3) * math.pi * r ** 3

jari_jari = float(input("Masukkan jari-jari: "))

hasil = volume_bola(jari_jari)

print("Volume bola =", hasil)
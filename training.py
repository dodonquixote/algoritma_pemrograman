# built-in functions
# suhu_siang = 35
# suhu_malam = 31
# abs(suhu_malam - suhu_siang)

# abs(-9)

# # pseudocode implementation code
# fahrenheit = int(input("Masukkan suhu dalam Fahrenheit: "))
# celsius = (fahrenheit - 32) * 5/9
# print(f"Suhu dalam Celsius: {celsius:.2f}")

# ======= multi argument
# def cetak_jumlah(num1, num2):
#     result = num1 + num2
#     print(result)

# def main():
#     print('Jumlah dari 12 dan 45 adalah')
#     cetak_jumlah(angka1, angka2)

# angka1 = int(input('Masukkan angka pertama: '))
# angka2 = int(input('Masukkan angka kedua: '))


# main()

# akar_kuadrat.py
# Program ini mendemonstrasikan fungsi sqrt dalam module math
# import math # Import module math
# def main():
#     # Minta angka dari pengguna
#     num = float(input('Masukkan sebuah angka: '))
#     # Hitung akar kuadrat dari num menggunakan
#     # fungsi sqrt dalam module math
#     akar = math.sqrt(num)
#     # Tampilkan akar dari num
#     print(f'Akar kuadrat dari {num} adalah {akar}.')
# # Panggil fungsi main
# main()

# random
# dalam interval 0 s.d 10.

# import random

# def main():
#     print('Integer acak: ', random.randint(0, 1000))

# main()

# # if statement
# def main():
#     nilai = float(input('Masukkan nilai ujian: '))
#     if nilai >= 60:
#         print('Anda lulus!')
#     if nilai < 60:
#         print('Anda tidak lulus!')


# main()

# if else statement
# def main():
#     nilai = float(input('Masukkan nilai ujian: '))
#     if nilai >= 60:
#         print('Anda lulus!')
#     else:
#         print('Anda tidak lulus!')

# main()

# # if elif else statement
# def main():
#     nilai = float(input('Masukkan nilai ujian: '))
#     if nilai >= 85:
#         print('Nilai Anda A')
#     elif nilai >= 70:
#         print('Nilai Anda B')
#     elif nilai >= 60:
#         print('Nilai Anda C')
#     else:
#         print('Nilai Anda D')

# main()

# loop while
# Menampilkan hello sebanyak 7 kali
# menggunakan loop while
# def main():
#     i = 3
#     while i < 10:
#         print('Hello ke', i)
#         i += 1

# main()


# loop for
# menampilkan hello
# def main():
#     for i in range(5):
#         print('Hello ke', i)
#         i += 1

# main()

# Program ini mensimulasikan saldo deposito dengan
# bunga majemuk sebesar 8% dan menghitung berapa lama
# saldo deposito menjadi dua kali lipat
# def main():
#     # Constant bunga 8% setahun
#     BUNGA = 0.08
#     # Inisialisasi akumulator saldo
#     saldo = 0.0
#     # Variabel tahun berjalan
#     tahun = 0
#     # Minta saldo awal ke pengguna
#     saldo_awal = float(input('Masukkan saldo awal: '))
#     # Tetapkan saldo ke saldo_awal
#     saldo = saldo_awal
#     # Hitung saldo per tahun dan berhenti ketika
#     # saldo akumulasi lebih besar dari 2 x saldo_awal
#     while saldo <= saldo_awal * 2:
#         # Saldo tahun ke n = saldo tahun ke (n-1) +
#         # BUNGA * saldo tahun ke (n-1)
#         saldo += BUNGA * saldo
#         # Inkrementasi tahun berjalan
#         tahun += 1
#         # Tampilkan saldo per tahun
#         print(f'Saldo tahun ke-{tahun}: {saldo:,.2f}')
#     # Tampilkan lama tahun untuk mendapatkan
#     # saldo akhir 2 x saldo awal
#     print(f'\nWaktu yang dibutuhkan untuk melipatgandakan saldo awal: {tahun} tahun')
#     print(f'Saldo akhir: {saldo:,.2f} ')

# # Panggil fungsi main
# main()

# pola_segitiga.py
# Program ini mencetak pola segitiga
# def main():
#     ALAS = 20
#     for baris in range(ALAS):
#         for kolom in range(baris + 1):
#             print('*', end='')
#         print()

# main()


# method pada list =======
# my_list = [1, 2, 3, 4, 5]
# my_list.append(6)
# print(my_list)

# my_list.reverse()
# print(my_list)

# my_list.index(4)
# print(my_list.index(4))

# my_list.count(2)
# print(my_list.count(2))

# my_list.remove(3)
# print(my_list)

# my_list.pop()
# print(my_list)

# method string ==============
# my_string = " ello, World!"
# print(my_string.upper())
# print(my_string.lower())
# print(my_string.lstrip())
# print(my_string.rstrip())
# print(my_string.strip())
# print(my_string.capitalize())

# tulis_file.py
# Program ini mendemonstrasikan menulis teks
# ke sebuah file teks
# def main():
# # Buat object file dengan fungsi open
#     outfile = open('presiden.txt', 'w')
#     # Tuliskan tiga nama presiden pertama Indonesia
#     # ke file
#     outfile.write('Sukarno\n')
#     outfile.write('Suharto\n')
#     outfile.write('B.J. Habibie\n')
#     # Tutup file
#     outfile.close()

#  # Panggil fungsi main
# main()

# baca_file.py
# Program ini mendemonstrasikan membaca sebuah file teks

# def main():
#     # Buat sebuah object file dengan fungsi open
#     file = open('presiden.txt', 'r')
#     # Baca semua isi teks dengan method read dari object file
#     isi_file = file.read()
#     # Tampilkan isi file
#     print(isi_file)
#     # Tutup file
#     file.close()

# # Panggil fungsi main
# main()

# tulis_file_append.py
# Program ini mendemonstrasikan menulis teks
# ke sebuah file teks dengan modus 'a'.
# def main():
#     # Buat object file dengan fungsi open
#     outfile = open('presiden.txt', 'a')
#     # Tuliskan tiga nama presiden pertama Indonesia
#     # ke file
#     outfile.write('Abdurrahman Wahid\n')
#     outfile.write('Megawati Sukarnoputri\n')
#     outfile.write('Susilo Bambang Yudhoyono\n')
#     # Tutup file
#     outfile.close()

# # Panggil fungsi main
# main()


# statement with
# with open('data.txt', 'w') as file:
#     file.write('Data baris ke-1\n')
#     file.write('Data baris ke-2\n')


# upah kotor
# Program ini menampilkan total jumlah penjualan
# dalam file penjualan.txt
# def main():
#     # Inisialisasi akumulator
#     total = 0.0
#     try:
#         # Ambil banyak jam bekerja
#         jam_kerja = int(input('Berapa jam Anda bekerja? '))
#         # Ambil upah per jam
#         upah_jam = float(input('Masukkan upah per jam: '))
#         # Hitung upah kotor
#         upah_kotor = jam_kerja * upah_jam
#         # Tampilkan upah kotor
#         print(f'Upah kotor: Rp.{upah_kotor:,.2f}')
#     except ValueError:
#         print('ERROR: Jam kerja dan upah per jam harus berupa angka.')

# # Panggil fungsi main.
# main()


# fibonacci.py
# Program ini mendemonstrasikan barisan Fibonacci

# fibonacci.py
# Program ini mendemonstrasikan barisan Fibonacci

# Definisi fungsi fibonacci
# from operator import index


# def fibo(n):
#     # Base Cases
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fibo(n - 1) + fibo(n - 2)

# # Fungsi main untuk menguji fungsi Fibonacci
# def main():
#     n = int(input('Masukkan nilai n: '))
#     f = fibo(n)
#     print(f'Suku ke-{n} dari barisan Fibonacci: {f}')

# # Panggil fungsi main langsung
# main()



# Fungsi Rekursif case fibonacci
# def fibo(n):
#     # Base Cases
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fibo(n - 1) + fibo(n - 2)

# def main():
#     n = int(input('Masukkan nilai n: '))
#     f = fibo(n)
#     print(f'Suku ke-{n} dari barisan Fibonacci: {f}')

# main()

# class Dog:
#     def __init__(self, jenis, warna):
#         self.jenis = jenis
#         self.warna = warna

#     def bark(self):
#         return f"{self.jenis} says Woof!"

#     def info(self):
#         return f"Jenis: {self.jenis}, Warna: {self.warna}"
    

# Program ini mendemonstrasikan algoritma
# pencarian linear
# Fungsi linear_search mengimplementasikan algoritma pencarian linear
# def linear_search(num, data):
#     for index in range(len(data)):
#         if num == data[index]:
#             return index
#     return -1
# # Fungsi main untuk menguji pencarian linear
# def main():
#     num = 73
#     data = [23, 34, 35, 43, 58, 65, 73, 81, 86, 90]
#     index = linear_search(num, data)
#     if index == -1:
#         print('Data tidak ditemukan')
#     else:
#         print(f'Data ditemukan pada indeks ke-{index}')
# main()


# selection_sort.py
# Program ini mendemonstrasikan selection sort
# Fungsi yang mencari indeks minimun dari data dalam list
# def indeks_minimum(data):
#     indeks_min = 0
#     min = data[indeks_min]
#     for indeks in range(1, len(data)):
#         if data[indeks] <= min:
#             indeks_min = indeks
#             min = data[indeks_min]
            
#     return indeks_min
# # Fungsi yang mengimplementasikan algoritma selection sort
# def selection_sort(data):
#     data_tersortir = []
#     for i in range(len(data)):
#         indeks_min = indeks_minimum(data)
#         data_tersortir.append(data[indeks_min])
#         data.pop(indeks_min)
#     return data_tersortir
# # Fungsi main untuk menguji selection sort
# def main():
#     data = [35, 73, 90, 65, 23, 86, 43, 81, 34, 58]
#     data_tersortir = selection_sort(data)
#     print(data_tersortir)
# main()


# heli = Dog('terrier', 'coklat')
# bleki = Dog('bulldog', 'hitam')
# snowy = Dog('terrier', 'putih')

# print(heli.bark())
# print(heli.info())

# print(bleki.bark())
# print(bleki.info())

# print(snowy.bark())
# print(snowy.info())

# ==== case inheritance ====
# class Orang:
#     def __init__(self, nama, umur):
#         self.__nama = nama
#         self.__umur = umur  # diperbaiki dari __namaumur

#     def get_nama(self):
#         return self.__nama

#     def get_umur(self):
#         return self.__umur

#     def info(self):
#         return f"Nama: {self.__nama}, Umur: {self.__umur}"

# class Mahasiswa(Orang):
#     def __init__(self, nama, umur, nim):
#         Orang.__init__(self, nama, umur)
#         self.__nim = nim

#     # def get_nim(self):
#     #     return self.__nim

#     def info(self):
#         return f"Nama: {self.get_nama()}, Umur: {self.get_umur()}, NIM: {self.__nim()}"

# saya = Mahasiswa("Budi", 20, "123456")
# print(saya.info())
# print(saya.get_nama())
# print(saya.get_umur())
# print(saya.get_nim())



# ====case inheritance====
# class Mobil:
#     def __init__(self, merk, model, harga):
#         self.__merk = merk
#         self.__model = model
#         self.__harga = harga

#     def get_merk(self):
#         return self.__merk

#     def get_model(self):
#         return self.__model

#     def get_harga(self):
#         return self.__harga

#     def info(self):
#         return f"Merk: {self.get_merk()}, Model: {self.get_model()}, harga: {self.get_harga()}"
    
# class Sedan(Mobil):
#     def __init__(self, merk, model, harga, jumlah_pintu):
#         super().__init__(merk, model, harga)
#         self.__jumlah_pintu = jumlah_pintu

#     def get_jumlah_pintu(self):
#         return self.__jumlah_pintu

#     def info(self):
#         return f"{super().info()}, Jumlah Pintu: {self.get_jumlah_pintu()}"
    
# class SUV(Mobil):
#     def __init__(self, merk, model, harga, kapasitas_penumpang):
#         super().__init__(merk, model, harga)
#         self.__kapasitas_penumpang = kapasitas_penumpang

#     def get_kapasitas_penumpang(self):
#         return self.__kapasitas_penumpang

#     def info(self):
#         return f"{super().info()}, Ground Clearance: {self.get_kapasitas_penumpang()}"

# class Pickup(Mobil):
#     def __init__(self, merk, model, harga, tipe_penggerak):
#         super().__init__(merk, model, harga)
#         self.__tipe_penggerak = tipe_penggerak

#     def get_tipe_penggerak(self):
#         return self.__tipe_penggerak

#     def info(self):
#         return f"{super().info()}, Kapasitas Bed: {self.get_tipe_penggerak()}"

# mobil1 = Sedan("Toyota", "Camry", 30000, 4)
# mobil2 = SUV("Honda", "CR-V", 35000, 5)
# mobil3 = Pickup("Ford", "F-150", 40000, "4WD")

# print("======data mobil======")
# print(mobil1.info())
# print(mobil2.info())
# print(mobil3.info())

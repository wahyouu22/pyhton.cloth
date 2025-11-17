print("SELAMAT DATANG DI J-Ba\'an clothes")
userinput = input("Tekan y jika ingin memulai : ")
if userinput == "y" or  userinput == "Y" :
    print("Welcome")

#mengakses modul
from datetime import datetime
saat_ini = datetime.now()
tgl_jam = saat_ini.strftime("%d-%m-%Y %H:%M:%S") # format dd/mm/YY H:M:S

#mengakses modul
import pandas as pd 

#mengakses modul
from prettytable import PrettyTable
x = PrettyTable()

from prettytable import PrettyTable
field_names = PrettyTable(["NO","PAKAIAN","UKURAN","HARGA"])

#tabel untuk menu
x.field_names = ("NO","PAKAIAN","UKURAN","HARGA")
x.add_row(["1","Kemeja","S-XL","Rp.100K"])
x.add_row(["2","Crewneck","S-XL","Rp.100K"])
x.add_row(["3","Kaos lengan pendek","S-XL","Rp.75K"])
x.add_row(["4","Kaos lengan panjang","S-XL","Rp.80K"])
x.add_row(["5","Celana chino pendek","39-41","Rp.125k"])
x.add_row(["6","Celana chino panjang","39-41","Rp.150K"])
x.add_row(["7","Celana Jeans","39-41","Rp.150K"])
x.add_row(["8","Celana jogger","39-41","Rp.130K"])

print(x)

#variabel list
kode = []
ukuran = []
merk = []
harga = []
jmlhpotong = []
jmlhharga = []

banyakjenis = int(input("Banyak jenis : "))#untuk menentukan berapa banyak perulangan

#input dan logika if
def proses() :
    global jmlhpotong
    global harga
    for i in range(banyakjenis):
        print ("Jenis Ke - " + str(i+1))
        kode.append(int(input("\tSilahkan masukan pilihan anda dengan angka [1-8] : ")))
        ukuran.append(input("\tSilahkan pilih ukurannya\t : "))
        jmlhpotong.append(int(input("\tBerapa potong yang ingin di beli : ")))
        if kode[i] == "1" :
            merk.append("Kemeja")
            if ukuran == "s" or ukuran == "S" :
                harga.append(100000)
            elif ukuran == "l" or ukuran == "L" :
                harga.append(100000)
            else : 
                ukuran == "xl" or ukuran == "Xl"
                harga.append(100000)
        elif kode[i] == "2" :
            merk.append("Crewneck")
            if ukuran == "s" or ukuran == "S" :
                harga.append(100000)
            elif ukuran == "l" or ukuran == "L" :
                harga.append(100000)
            else : 
                ukuran == "xl" or ukuran == "Xl"
                harga.append(100000)
        elif kode[i] == "3" :
            merk.append("Kaos lengan pendek")
            if ukuran == "s" or ukuran == "S" :
                harga.append(75000)
            elif ukuran == "l" or ukuran == "L" :
                harga.append(75000)
            else : 
                ukuran == "xl" or ukuran == "Xl"
                harga.append(75000)
        elif kode[i] == "4" :
            merk.append("Kaos lengan panjang")
            if ukuran == "s" or ukuran == "S" :
                harga.append(80000)
            elif ukuran == "l" or ukuran == "L" :
                harga.append(80000)
            else : 
                ukuran == "xl" or ukuran == "Xl"
                harga.append(80000)
        elif kode[i] == "5" :
            merk.append("Celana chino pendek")
            if ukuran == "39" :
                harga.append(125000)
            elif ukuran == "40" :
                harga.append(125000)
            else : 
                ukuran == "41"
                harga.append(125000)
        elif kode[i] == "6" :
            merk.append("Celana chino panjang")
            if ukuran == "39" :
                harga.append(150000)
            elif ukuran == "40" :
                harga.append(150000)
            else : 
                ukuran == "41"
                harga.append(150000)
        elif kode[i] == "7" :
            merk.append("Celana Jeans")
            if ukuran == "39" :
                harga.append(150000)
            elif ukuran == "40" :
                harga.append(150000)
            else : 
                ukuran == "41"
                harga.append(150000)
        elif kode[i] == "8" :
            merk.append("Celana jogger")
            if ukuran == "39" :
                harga.append(130000)
            elif ukuran == "40" :
                harga.append(130000)
            else : 
                ukuran == "41"
                harga.append(130000)
        else :
            merk.append("\t\tANDA SALAH MEMASUKAN NO PILIHAN")
            harga.append(0)

proses()



    # proses perhitungan
def hitung() :
        global ubay
        global jumbay
        jumbay = 0
        for i in range(banyakjenis) :
            jmlhharga.append(harga[i]*jmlhpotong[i])
            jumbay = jumbay+jmlhharga[i]
        print("")
        print("Proses Perhitungan...")
        print("Total\t\t   : Rp.","{:,}".format(jumbay))
        ubay = int(input("Masukan uang bayar : Rp. "))
        if ubay > jumbay :
            print("Kembalian\t   : Rp.","{:,}".format(ubay-jumbay))
        elif ubay == jumbay :
            print("Kembalian\t   : Rp. 0")
        else :
            print("Kurang\t\t   : Rp.","{:,}".format(ubay-jumbay))
        print("")
hitung()


    # output
def struk() :
        print("Proses mencetak struk...")
        print("--------------------------------------------------")
        print("\t\tJ-B'an clothes")
        print("\t Jl. Raya Halim kusuma no. 17")
        print("\t     Telp/wa 085771736746")
        print("--------------------------------------------------")
        print("\t     ",tgl_jam)
        print("--------------------------------------------------")
        tblStruk = {
        "Merk": merk,
        "Ukuran": ukuran,
        "Qty": jmlhpotong,
        "Harga": harga,
        "Total": jmlhharga,
        }
        strukPandas = pd.DataFrame(tblStruk)
        print(strukPandas)
        print("") 
        print("--------------------------------------------------")
        print("\t\t\tTotal\t  : Rp.","{:,}".format(jumbay))
        print("\t\t\tBayar\t  : Rp.","{:,}".format(ubay))
        if ubay > jumbay :
            print("\t\t\tKembalian : Rp.","{:,}".format(ubay-jumbay))
        elif ubay == jumbay :
            print("\t\t\tKembalian : Rp. 0")
        else :
            print("\t\t\tKurang    : Rp.","{:,}".format(ubay-jumbay))
        print("--------------------------------------------------")
        print("\t\tTERIMAKASIH")
        print("\t   SELAMAT BELANJA KEMBALI")
struk()

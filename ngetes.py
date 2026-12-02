class Buku():
    def __init__(self, judul, penulis, jum_eksemplar) :
        self.judul = judul                   #sebagai atribut atau data judul
        self.penulis = penulis               #sebagai atribut atau data penulis
        self.jum_eksemplar = jum_eksemplar   #sebagai stok buku
                                             #self adalah parameter yang digunakan untuk mereferensikan objek yang ada
    def dipinjam(self, jum_eksemplar):
        if self.jum_eksemplar >= jum_eksemplar:
            self.jum_eksemplar -= jum_eksemplar

    def dikembalikan(self, jum_eksemplar):
        self.jum_eksemplar += jum_eksemplar
  
        
b1 = Buku("Cara Menjadi Orang Ganteng", "Ghaizan", 1000)     #b1 adalah objek dari class Buku
print(b1)
print(b1.judul, b1.penulis, b1.jum_eksemplar)
b1.dipinjam(5)
print(b1.judul, b1.penulis, b1.jum_eksemplar)
b1.dikembalikan(5)
print(b1.judul, b1.penulis, b1.jum_eksemplar)

class Lampu:
    def __init__(self) :
        self.menyala = False

    def nyalakan(self):
        self.menyala = not self.menyala


lampu = Lampu()                  #jalankan dengan terminal dengan "Ctrl + ~"
lampu.nyalakan()                 #lalu panggil nama folder dan file python yang ingin dijalankan, misal "python DDP/ngetes.py"
print(lampu.menyala)             #cetak status lampu
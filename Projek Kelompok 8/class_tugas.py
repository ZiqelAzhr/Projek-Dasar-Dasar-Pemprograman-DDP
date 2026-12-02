# class_tugas.py
# Rancangan class Tugas dan TugasKelompok (versi simpel untuk belajar)
#
# Ingat:
# - CLASS     = cetakan / blueprint
# - OBJEK     = hasil cetakan (satu tugas nyata)
# - ATRIBUT   = data yang dimiliki objek (nama, matkul, dst)
# - METHOD    = aksi yang bisa dilakukan objek (cek status, tandai selesai)


# ============================================================
# CLASS 1: Tugas (tugas individu)
# ============================================================
class Tugas:

    # __init__ jalan otomatis saat objek dibuat. Isinya: atribut awal.
    # "self" artinya "objek ini sendiri".
    def __init__(self, nama, matkul, sisa_hari):
        self.nama = nama
        self.matkul = matkul
        self.sisa_hari = int(sisa_hari)   # diubah ke angka
        self.jenis = "Individu"
        self.selesai = False              # awalnya belum selesai

    # METHOD 1: menentukan status berdasarkan sisa hari
    def status(self):
        if self.sisa_hari < 0:
            return "Terlambat"
        elif self.sisa_hari <= 2:
            return "Mendesak"
        else:
            return "Aman"

    # METHOD 2: pesan pengingat
    def pengingat(self):
        if self.selesai == True:
            return "Tugas sudah selesai."
        elif self.status() == "Terlambat":
            return "Tugas sudah lewat tenggat! Segera kumpulkan."
        elif self.status() == "Mendesak":
            return "Tenggat tinggal " + str(self.sisa_hari) + " hari lagi. Kerjakan sekarang!"
        else:
            return "Masih ada " + str(self.sisa_hari) + " hari. Cicil dari sekarang."

    # METHOD 3: tandai tugas sudah selesai
    def tandai_selesai(self):
        self.selesai = True


# ============================================================
# CLASS 2: TugasKelompok (turunan dari Tugas = INHERITANCE)
# Semua atribut & method Tugas otomatis ikut dimiliki.
# Yang ditambah: atribut jumlah_anggota, dan pengingat yang beda.
# ============================================================
class TugasKelompok(Tugas):

    def __init__(self, nama, matkul, sisa_hari, jumlah_anggota):
        # panggil __init__ milik Tugas dulu supaya atribut dasarnya terisi
        super().__init__(nama, matkul, sisa_hari)
        self.jenis = "Kelompok"                  # menimpa nilai "Individu"
        self.jumlah_anggota = int(jumlah_anggota)  # atribut baru

    # Method pengingat DITIMPA (override): isinya dibuat beda dari Tugas
    def pengingat(self):
        if self.selesai == True:
            return "Tugas kelompok sudah selesai."
        else:
            return ("Tugas kelompok (" + str(self.jumlah_anggota) +
                    " anggota). Segera koordinasi! Sisa " +
                    str(self.sisa_hari) + " hari.")


# ============================================================
# COBA JALANKAN (untuk testing class di atas)
# Bagian ini cuma jalan kalau file ini dijalankan langsung.
# ============================================================
if __name__ == "__main__":
    # membuat OBJEK dari class
    t1 = Tugas("Laporan Praktikum", "Matematika Komputer", 5)
    t2 = Tugas("Makalah", "Bahasa Indonesia", 1)
    t3 = TugasKelompok("Proyek Akhir DDP", "Dasar Pemrograman", 3, 4)

    daftar = [t1, t2, t3]

    # perulangan: tampilkan semua tugas
    for t in daftar:
        print("Tugas     :", t.nama)
        print("Jenis     :", t.jenis)
        print("Status    :", t.status())
        print("Pengingat :", t.pengingat())
        print("---")

    # coba tandai selesai
    t2.tandai_selesai()
    print("Setelah ditandai selesai:", t2.pengingat())

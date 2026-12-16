"""
logika.py - Logika inti aplikasi Study Planner (Kelompok 8, DDP TI01)

File ini berisi SEMUA logika (tanpa tampilan). Tampilan Streamlit ada di app.py,
yang memakai file ini lewat:  import logika

Aturan file ini: tidak ada input() dan tidak ada print() di luar blok uji
(if __name__ == "__main__"), supaya fungsi-fungsinya bisa dipanggil dari app.py.

Isi file:
  0. inisialisasi_data()                              -> node "Inisialisasi Data" di flowchart
  1. FITUR 1: ubah_waktu, validasi_jadwal, cek_bentrok,
              urutkan_jadwal                          -> ditulis Rayhan (cek_bentrok.py)
  2. FITUR 2: class Tugas, class TugasKelompok,
              validasi_tugas, buat_tugas,
              urutkan_tugas (merge sort), data_tabel_tugas
                                                      -> ditulis Ziqel
  3. FITUR 3: rekap_jam_belajar()                     -> bagian Nicky (belum diisi)
  4. FITUR 4: evaluasi_belajar()                      -> bagian Anida (belum diisi)
"""

from datetime import datetime


# ============================================================
# 0. INISIALISASI DATA
# Flowchart: "Tampilkan Halaman Web (app.py) & Inisialisasi Data (logika.py)
#             (List Jadwal Kuliah, List Tugas, Data Sesi Belajar)"
# ============================================================
def inisialisasi_data():
    """Mengembalikan wadah data kosong untuk satu sesi pemakaian aplikasi."""
    return {
        "jadwal": [],   # list of dictionary (Fitur 1)
        "tugas": [],    # list of object Tugas / TugasKelompok (Fitur 2)
        "sesi": [],     # list of tuple (mata kuliah, menit, hari) (Fitur 3)
    }


# ============================================================
# FITUR 1: PENGELOLAAN JADWAL KULIAH (ditulis Rayhan - cek_bentrok.py)
# Jadwal disimpan sebagai dictionary:
#   {"nama_matkul": ..., "hari": ..., "jam_mulai": "HH:MM", "jam_selesai": "HH:MM"}
# ============================================================
URUTAN_HARI = {
    "Senin": 1, "Selasa": 2, "Rabu": 3, "Kamis": 4,
    "Jumat": 5, "Sabtu": 6, "Minggu": 7,
}
DAFTAR_HARI = list(URUTAN_HARI)   # untuk pilihan st.selectbox di app.py


def ubah_waktu(jam):
    """Mengubah teks 'HH:MM' menjadi objek waktu agar bisa dibandingkan."""
    return datetime.strptime(jam, "%H:%M")


def validasi_jadwal(jadwal):
    """Memeriksa kolom kosong, nama hari, format jam, dan urutan jam.
    Mengembalikan (True/False, pesan)."""
    if not all(jadwal.values()):
        return False, "Input tidak boleh kosong!"

    # (ditambahkan) pemeriksaan hari dipindah ke sini; di cek_bentrok.py
    # pemeriksaan ini ada di program utama sehingga tidak ikut terpanggil dari app.py
    if jadwal["hari"] not in URUTAN_HARI:
        return False, "Nama hari tidak valid!"

    try:
        mulai = ubah_waktu(jadwal["jam_mulai"])
        selesai = ubah_waktu(jadwal["jam_selesai"])
    except ValueError:
        return False, "Format jam salah! Gunakan HH:MM."

    if selesai <= mulai:
        return False, "Jam selesai harus lebih besar dari jam mulai!"

    return True, "Jadwal valid."


def cek_bentrok(jadwal_baru, daftar_jadwal):
    """Mengembalikan list jadwal lama yang bentrok dengan jadwal baru.
    Dua jadwal bentrok jika harinya sama dan rentang jamnya saling menimpa."""
    mulai_baru = ubah_waktu(jadwal_baru["jam_mulai"])
    selesai_baru = ubah_waktu(jadwal_baru["jam_selesai"])

    bentrok = []
    for jadwal in daftar_jadwal:
        if jadwal["hari"] == jadwal_baru["hari"]:
            mulai_lama = ubah_waktu(jadwal["jam_mulai"])
            selesai_lama = ubah_waktu(jadwal["jam_selesai"])
            if mulai_baru < selesai_lama and selesai_baru > mulai_lama:
                bentrok.append(jadwal)
    return bentrok


def urutkan_jadwal(daftar_jadwal):
    """Mengurutkan jadwal berdasarkan hari (Senin dulu), lalu jam mulai."""
    return sorted(
        daftar_jadwal,
        key=lambda x: (URUTAN_HARI[x["hari"]], ubah_waktu(x["jam_mulai"]))
    )


# ============================================================
# FITUR 2: PENGELOLAAN TUGAS & PENGINGAT TENGGAT (ditulis Ziqel)
# Konsep DDP: class & objek, inheritance, rekursif, percabangan, list.
# ============================================================

# ------------------------------------------------------------
# CLASS 1: Tugas (tugas individu)
# ------------------------------------------------------------
class Tugas:
    BATAS_MENDESAK = 2   # class attribute: sisa hari <= 2 dianggap mendesak

    def __init__(self, nama, matkul, sisa_hari):
        self.nama = nama
        self.matkul = matkul
        self.sisa_hari = int(sisa_hari)   # konversi tipe data (flowchart)
        self.jenis = "Individu"
        self.selesai = False              # awalnya belum selesai

    def status(self):
        """Terlambat / Mendesak / Aman berdasarkan sisa hari."""
        if self.sisa_hari < 0:
            return "Terlambat"
        elif self.sisa_hari <= self.BATAS_MENDESAK:
            return "Mendesak"
        else:
            return "Aman"

    def teks_tenggat(self):
        """Teks sisa hari yang enak dibaca untuk kolom tabel."""
        if self.sisa_hari < 0:
            return "lewat " + str(abs(self.sisa_hari)) + " hari"
        elif self.sisa_hari == 0:
            return "hari ini"
        return str(self.sisa_hari) + " hari"

    def pengingat(self):
        """Pesan pengingat sesuai status tugas."""
        if self.selesai:
            return "Tugas sudah selesai."
        elif self.status() == "Terlambat":
            return "Tugas sudah lewat tenggat! Segera kumpulkan."
        elif self.status() == "Mendesak":
            return ("Tenggat tinggal " + str(self.sisa_hari) +
                    " hari lagi. Kerjakan sekarang!")
        else:
            return "Masih ada " + str(self.sisa_hari) + " hari. Cicil dari sekarang."

    def tandai_selesai(self):
        self.selesai = True


# ------------------------------------------------------------
# CLASS 2: TugasKelompok (anak dari Tugas = INHERITANCE)
# Tidak menulis ulang nama, matkul, sisa_hari, status(), teks_tenggat(),
# dan tandai_selesai(): semuanya diwarisi dari Tugas.
# ------------------------------------------------------------
class TugasKelompok(Tugas):

    def __init__(self, nama, matkul, sisa_hari, jumlah_anggota=None):
        super().__init__(nama, matkul, sisa_hari)   # isi atribut dasar dari induk
        self.jenis = "Kelompok"                     # menimpa "Individu"
        self.jumlah_anggota = jumlah_anggota        # atribut tambahan (boleh kosong)

    def pengingat(self):
        """Override: pesan khusus tugas kelompok (menyuruh koordinasi)."""
        if self.selesai:
            return "Tugas kelompok sudah selesai."
        if self.status() == "Terlambat":
            return "Tugas kelompok sudah lewat tenggat! Segera koordinasi dan kumpulkan."
        if self.jumlah_anggota:
            awal = "Tugas kelompok (" + str(self.jumlah_anggota) + " anggota). "
        else:
            awal = "Tugas kelompok. "
        return awal + "Segera koordinasi! Sisa " + str(self.sisa_hari) + " hari."


# ------------------------------------------------------------
# Validasi & pembuatan objek (flowchart: "Konversi Tipe Data Input" ->
# "Jenis Tugas (Individu / Kelompok)?" -> "Buat Objek ...")
# ------------------------------------------------------------
def validasi_tugas(nama, matkul, sisa_hari, jenis):
    """Memeriksa input form tugas. Mengembalikan (True/False, pesan)."""
    if not str(nama).strip() or not str(matkul).strip():
        return False, "Input tidak boleh kosong!"

    try:
        int(sisa_hari)
    except (ValueError, TypeError):
        return False, "Sisa hari harus berupa angka bulat!"

    if jenis not in ("Individu", "Kelompok"):
        return False, "Jenis tugas harus Individu atau Kelompok!"

    return True, "Tugas valid."


def buat_tugas(nama, matkul, sisa_hari, jenis, jumlah_anggota=None):
    """Membuat objek Tugas atau TugasKelompok sesuai jenis.
    Panggil validasi_tugas() dulu sebelum fungsi ini."""
    nama = str(nama).strip()
    matkul = str(matkul).strip()
    if jenis == "Kelompok":
        return TugasKelompok(nama, matkul, sisa_hari, jumlah_anggota)
    return Tugas(nama, matkul, sisa_hari)


# ------------------------------------------------------------
# URUTKAN TUGAS - REKURSIF (MERGE SORT)
# Resep 3 pertanyaan (Pertemuan 10):
#   1. Kasus terkecil : list berisi 0 atau 1 tugas -> sudah urut     (kondisi basis)
#   2. Memperkecil    : bagi list jadi dua bagian, urutkan masing-masing
#   3. Menyusun       : gabungkan dua list yang sudah urut jadi satu
# Kunci urut: sisa_hari kecil dulu (yang paling dekat/lewat tenggat di atas).
# ------------------------------------------------------------
def _gabung_terurut(kiri, kanan):
    """Menggabungkan dua list tugas yang SUDAH urut menjadi satu list urut."""
    hasil = []
    i = 0
    j = 0
    while i < len(kiri) and j < len(kanan):
        # tanda <= menjaga urutan awal jika sisa harinya sama (stabil)
        if kiri[i].sisa_hari <= kanan[j].sisa_hari:
            hasil.append(kiri[i])
            i += 1
        else:
            hasil.append(kanan[j])
            j += 1
    hasil.extend(kiri[i:])     # sisa yang belum terambil
    hasil.extend(kanan[j:])
    return hasil


def urutkan_tugas(daftar_tugas):
    """Mengembalikan list BARU berisi tugas terurut dari tenggat terdekat.
    List aslinya tidak diubah."""
    if len(daftar_tugas) <= 1:                      # kondisi basis
        return list(daftar_tugas)
    tengah = len(daftar_tugas) // 2
    kiri = urutkan_tugas(daftar_tugas[:tengah])     # langkah rekursif (separuh kiri)
    kanan = urutkan_tugas(daftar_tugas[tengah:])    # langkah rekursif (separuh kanan)
    return _gabung_terurut(kiri, kanan)


# ------------------------------------------------------------
# Data untuk tabel di app.py (flowchart: "Tampilkan Tabel Tugas Terurut,
# Status, dan Pengingat"). Hasilnya siap dipakai st.dataframe(...)
# ------------------------------------------------------------
def data_tabel_tugas(daftar_tugas):
    """List of dictionary, satu baris per tugas, sudah terurut."""
    baris = []
    for t in urutkan_tugas(daftar_tugas):
        baris.append({
            "Tugas": t.nama,
            "Mata Kuliah": t.matkul,
            "Jenis": t.jenis,
            "Tenggat": t.teks_tenggat(),
            "Status": t.status(),
            "Pengingat": t.pengingat(),
        })
    return baris


# ============================================================
# FITUR 3: PENCATATAN SESI BELAJAR  -> rekap_jam_belajar()  (bagian Nicky)
# FITUR 4: EVALUASI EFEKTIVITAS     -> evaluasi_belajar()   (bagian Anida)
# (tempel fungsi masing-masing di sini)
# ============================================================


# ============================================================
# BLOK UJI: hanya jalan kalau file ini dijalankan langsung (python logika.py),
# tidak jalan saat diimpor oleh app.py
# ============================================================
if __name__ == "__main__":
    print("=== UJI FITUR 2: TUGAS ===")
    data = inisialisasi_data()
    contoh = [
        ("Laporan Praktikum", "Matematika Komputer", 5, "Individu", None),
        ("Makalah", "Bahasa Indonesia", 1, "Individu", None),
        ("Proyek Akhir DDP", "Dasar Pemrograman", 3, "Kelompok", 4),
        ("Kuis Fisika", "Fisika", 9, "Individu", None),
        ("Resume Bab 3", "Kalkulus", -2, "Individu", None),
    ]
    for nama, matkul, sisa, jenis, anggota in contoh:
        valid, pesan = validasi_tugas(nama, matkul, sisa, jenis)
        if valid:
            data["tugas"].append(buat_tugas(nama, matkul, sisa, jenis, anggota))
        else:
            print("[ERROR]", pesan)

    print("Sebelum diurutkan:", [t.sisa_hari for t in data["tugas"]])
    terurut = urutkan_tugas(data["tugas"])
    print("Sesudah diurutkan:", [t.sisa_hari for t in terurut])
    for baris in data_tabel_tugas(data["tugas"]):
        print(baris["Tenggat"].ljust(12), baris["Status"].ljust(10),
              baris["Jenis"].ljust(9), baris["Tugas"], "->", baris["Pengingat"])

    print("\n=== UJI VALIDASI TUGAS ===")
    print(validasi_tugas("", "DDP", 3, "Individu"))
    print(validasi_tugas("Laporan", "DDP", "abc", "Individu"))
    print(validasi_tugas("Laporan", "DDP", 3, "Pasangan"))

    print("\n=== UJI FITUR 1: JADWAL ===")
    lama = {"nama_matkul": "Kalkulus", "hari": "Senin",
            "jam_mulai": "08:00", "jam_selesai": "10:00"}
    baru = {"nama_matkul": "Fisika", "hari": "Senin",
            "jam_mulai": "09:00", "jam_selesai": "11:00"}
    print(validasi_jadwal(baru))
    print("Bentrok dengan:", [j["nama_matkul"] for j in cek_bentrok(baru, [lama])])
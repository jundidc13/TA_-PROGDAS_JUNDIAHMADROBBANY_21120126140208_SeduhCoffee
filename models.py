"""
models.py  --  MODUL 5: OOP I (class, object, constructor, method)
Class: Minuman, Pelanggan, Barista, Cangkir.
"""
from data import (DATA_RESEP, DATA_PELANGGAN, TAHAP_PROSES,
                  PROSES_RESEP, BIAYA_ES, KAPASITAS_CANGKIR_ML, MAKS_LAYER)


class Minuman:
    def __init__(self, nama, harga, dingin, komposisi, urutan, langkah,
                 deskripsi, petunjuk, proses):
        self.nama = nama
        self.harga = harga
        self.dingin = dingin            # bool
        self.komposisi = komposisi      # dict {bahan: takaran}
        self.urutan = urutan            # list urutan penuangan
        self.langkah = langkah          # list cara pembuatan
        self.deskripsi = deskripsi
        self.petunjuk = petunjuk
        self.proses = proses            # list tahap proses (dict)

    def harga_jual(self):
        if self.dingin:
            return self.harga + BIAYA_ES
        return self.harga

    def suhu(self):
        if self.dingin:
            return "Dingin (disajikan dengan es batu)"
        return "Panas (sekitar 65-70 derajat C)"

    def total_volume(self):
        return sum(self.komposisi.values())


class Pelanggan:
    def __init__(self, nama, ras, karakter, minuman, dialog, avatar):
        self.nama = nama
        self.ras = ras
        self.karakter = karakter        # "Ramah" / "Tergesa-gesa" / "Kritikus"
        self.minuman = minuman          # objek Minuman
        self.dialog = dialog
        self.avatar = avatar            # dict: kulit, rambut, aksesori

    def sapa(self):
        if self.karakter == "Ramah":
            return "Halo, selamat malam! "
        elif self.karakter == "Tergesa-gesa":
            return "Cepat ya, aku tidak punya banyak waktu! "
        else:
            return "Hmph. Semoga kau tidak mengecewakanku. "

    def reaksi(self, skor):
        if skor >= 90:
            return "Luar biasa! Ini sempurna, terima kasih!"
        elif skor >= 70:
            return "Enak, terima kasih!"
        elif skor >= 50:
            return "Yah... lumayanlah."
        return "Hmm... rasanya kurang pas."

    def hitung_hasil(self, skor, harga):
        """Return (pendapatan, tip, perubahan_reputasi) sesuai karakter."""
        bayar = int(harga * skor / 100)
        if self.karakter == "Ramah":
            if skor >= 70:
                return bayar, int(harga * 0.10), 3
            elif skor >= 50:
                return bayar, int(harga * 0.05), 0
            return int(harga * 0.3), 0, -1
        elif self.karakter == "Tergesa-gesa":
            if skor >= 90:
                return bayar, int(harga * 0.05), 2
            elif skor >= 60:
                return bayar, 0, 1
            return 0, 0, -4
        else:  # Kritikus
            if skor >= 90:
                return harga, int(harga * 0.25), 5
            elif skor >= 85:
                return bayar, 0, 3
            return int(bayar * 0.5), 0, -6


class Barista:
    def __init__(self, nama):
        self.nama = nama
        self.uang = 0
        self.reputasi = 50

    def tambah_uang(self, jumlah):
        if jumlah > 0:
            self.uang += jumlah

    def ubah_reputasi(self, delta):
        self.reputasi = max(0, min(100, self.reputasi + delta))


class Cangkir:
    """Menyimpan tuangan bahan: list of (nama_bahan, jumlah)."""

    def __init__(self):
        self.layers = []

    def total_volume(self):
        total = 0
        for _, jumlah in self.layers:
            total += jumlah
        return total

    def kosong(self):
        return len(self.layers) == 0

    def tambah(self, nama, jumlah):
        """Return None jika berhasil, atau pesan error (str)."""
        if jumlah <= 0:
            return "Jumlah harus lebih dari 0."
        if len(self.layers) >= MAKS_LAYER:
            return "Tuangan sudah mencapai batas maksimal."
        if self.total_volume() + jumlah > KAPASITAS_CANGKIR_ML:
            return "Isi cangkir akan melebihi {} ml.".format(
                KAPASITAS_CANGKIR_ML)
        self.layers.append((nama, jumlah))
        return None

    def batalkan(self):
        """Membatalkan tuangan paling atas. Return item atau None."""
        if self.kosong():
            return None
        return self.layers.pop()

    def kosongkan(self):
        self.layers = []


def buat_minuman():
    """Membuat objek Minuman dari DATA_RESEP -> dict {nama: Minuman}."""
    hasil = {}
    for r in DATA_RESEP:
        hasil[r["nama"]] = Minuman(
            r["nama"], r["harga"], r["dingin"], r["komposisi"], r["urutan"],
            r["langkah"], r["deskripsi"], r["petunjuk"],
            [TAHAP_PROSES[k] for k in PROSES_RESEP[r["nama"]]])
    return hasil


def buat_pelanggan(daftar_minuman):
    hasil = []
    for p in DATA_PELANGGAN:
        hasil.append(Pelanggan(p["nama"], p["ras"], p["karakter"],
                               daftar_minuman[p["minuman"]], p["dialog"],
                               p["avatar"]))
    return hasil

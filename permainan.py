"""
permainan.py  --  MODUL 5 (OOP I): class Permainan
Mengatur alur game (hari, antrean, pesanan, tahap proses, penilaian)
TANPA menyentuh GUI.
"""
import random
from data import (PELANGGAN_PER_HARI, PENGALI_LEVEL, DATA_BAHAN,
                  WAKTU_SULIT, PENALTI_WAKTU)
from models import Barista, Cangkir, buat_minuman, buat_pelanggan
from logika import nilai_total, tentukan_bintang


class Permainan:
    def __init__(self, nama_barista="Barista"):
        self.minuman = buat_minuman()
        self.nama_minuman = list(self.minuman.keys())
        self.semua_pelanggan = buat_pelanggan(self.minuman)
        self.barista = Barista(nama_barista)
        self.cangkir = Cangkir()
        self.level = "Normal"           # pilihan level untuk pelanggan berikutnya
        self.level_aktif = "Normal"     # level pesanan yang sedang berjalan
        self.waktu_batas = None         # detik, None = tanpa batas waktu
        self.proses_benar = 0
        self.hari = 1
        self.antrian = []
        self.pelanggan = None
        self.target = None
        self.latihan = False
        self.pendapatan_hari = 0
        self.skor_hari = []

    def mulai_hari(self):
        self.pendapatan_hari = 0
        self.skor_hari = []
        self.antrian = []
        jumlah = min(PELANGGAN_PER_HARI + self.hari - 1,
                     len(self.semua_pelanggan))
        while len(self.antrian) < jumlah:             # MODUL 3: while
            kandidat = random.choice(self.semua_pelanggan)
            if kandidat not in self.antrian:
                self.antrian.append(kandidat)
        self.pelanggan = None
        self.target = None
        self.latihan = False
        self.waktu_batas = None
        self.cangkir.kosongkan()

    def panggil(self):
        """Return None jika berhasil, atau pesan error."""
        if self.pelanggan is not None or self.latihan:
            return "Selesaikan pesanan yang sedang berjalan dulu."
        if len(self.antrian) == 0:
            return "Tidak ada pelanggan lagi hari ini."
        self.pelanggan = self.antrian.pop(0)
        self.target = self.pelanggan.minuman
        self.level_aktif = self.level
        if self.level_aktif == "Sulit":
            self.waktu_batas = WAKTU_SULIT
        else:
            self.waktu_batas = None
        self.proses_benar = 0
        self.cangkir.kosongkan()
        return None

    def mulai_latihan(self, nama_minuman):
        if self.pelanggan is not None:
            return "Selesaikan pesanan pelanggan dulu."
        self.target = self.minuman[nama_minuman]
        self.latihan = True
        self.waktu_batas = None
        self.proses_benar = 0
        self.cangkir.kosongkan()
        return None

    def daftar_tahap(self):
        """Tahap proses (kuis) untuk minuman yang sedang dibuat."""
        return self.target.proses

    def catat_proses(self, jumlah_benar):
        self.proses_benar = jumlah_benar

    def catatan(self):
        """Teks catatan pesanan sesuai level kesulitan."""
        if self.target is None:
            return "-"
        m = self.target
        if self.latihan or self.level_aktif == "Mudah":
            baris = ["Pesanan: " + m.nama]
            for bahan, takaran in m.komposisi.items():
                baris.append("  - {}: {} {}".format(
                    bahan, takaran, DATA_BAHAN[bahan][0]))
            baris.append("Urutan: " + " > ".join(m.urutan))
            return "\n".join(baris)
        elif self.level_aktif == "Normal":
            return ("Pesanan: {}\n(Lupa takarannya? Buka tab 'Buku Resep'.)"
                    .format(m.nama))
        return ("Pesanan: (tidak disebutkan)\nTebak dari ciri-ciri:\n{}\n"
                "Batas waktu: {} detik".format(m.petunjuk, WAKTU_SULIT))

    def sajikan(self, waktu_habis=False):
        """Return (hasil_dict, pesan_error)."""
        if self.target is None:
            return None, "Panggil pelanggan atau mulai latihan dulu."
        if self.cangkir.kosong() and not waktu_habis:
            return None, "Cangkir masih kosong."

        m = self.target
        nilai = nilai_total(m, self.cangkir.layers, self.proses_benar,
                            len(m.proses))
        if waktu_habis:                                # MODUL 2: if
            nilai["total"] = int(nilai["total"] * PENALTI_WAKTU)
        skor = nilai["total"]
        bintang, label = tentukan_bintang(skor)
        hasil = {"minuman": m, "nilai": nilai, "bintang": bintang,
                 "label": label, "latihan": self.latihan,
                 "waktu_habis": waktu_habis, "avatar": None,
                 "pendapatan": 0, "tip": 0, "d_rep": 0,
                 "reaksi": "", "hari_selesai": False}

        if self.latihan:
            self.latihan = False
            self.target = None
            return hasil, None

        p = self.pelanggan
        harga = int(m.harga_jual() * PENGALI_LEVEL[self.level_aktif])
        pendapatan, tip, d_rep = p.hitung_hasil(skor, harga)
        self.barista.tambah_uang(pendapatan + tip)
        self.barista.ubah_reputasi(d_rep)
        self.pendapatan_hari += pendapatan + tip
        self.skor_hari.append(skor)
        hasil.update({"pendapatan": pendapatan, "tip": tip, "d_rep": d_rep,
                      "avatar": p.avatar,
                      "reaksi": '{}: "{}"'.format(p.nama, p.reaksi(skor)),
                      "hari_selesai": len(self.antrian) == 0})
        self.pelanggan = None
        self.target = None
        self.waktu_batas = None
        return hasil, None

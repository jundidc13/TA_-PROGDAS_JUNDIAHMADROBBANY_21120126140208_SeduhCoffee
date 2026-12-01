"""
logika.py  --  MODUL 4: Function & Method
              (juga memakai Modul 2: Pengkondisian dan Modul 3: Perulangan)
Fungsi-fungsi penilaian & format. Dipisah dari GUI agar mudah dipakai ulang.
"""
from data import (TOLERANSI, BOBOT_TAKARAN, BOBOT_URUTAN, BOBOT_BAHAN,
                  BOBOT_PROSES, BATAS_BINTANG)


def format_rupiah(angka):
    return "Rp {:,}".format(int(angka)).replace(",", ".")


def agregasi_isi(layers):
    """[(bahan, jumlah), ...] -> {bahan: total}. Urutan kemunculan dijaga."""
    hasil = {}
    for nama, jumlah in layers:                       # MODUL 3: for
        hasil[nama] = hasil.get(nama, 0) + jumlah
    return hasil


def akurasi_takaran(target, diberi):
    """Mengembalikan 0.0 - 1.0. Selisih <= TOLERANSI dianggap tepat."""
    if target <= 0:                                   # MODUL 2: if
        return 0.0
    selisih = abs(diberi - target) / target
    if selisih <= TOLERANSI:
        return 1.0
    return max(0.0, 1.0 - selisih)


def skor_takaran(komposisi, isi):
    total = 0.0
    rincian = []
    for bahan, target in komposisi.items():
        diberi = isi.get(bahan, 0)
        akurasi = akurasi_takaran(target, diberi)
        total += akurasi
        if akurasi == 1.0:
            status = "tepat"
        elif diberi < target:
            status = "kurang"
        else:
            status = "berlebih"
        rincian.append((bahan, diberi, target, status))
    return total / len(komposisi) * BOBOT_TAKARAN, rincian


def skor_urutan(urutan_resep, isi):
    urutan_pemain = [b for b in isi if b in urutan_resep]
    benar = 0
    for i in range(len(urutan_resep)):
        if i < len(urutan_pemain) and urutan_pemain[i] == urutan_resep[i]:
            benar += 1
    return benar / len(urutan_resep) * BOBOT_URUTAN, urutan_pemain


def cari_bahan_salah(komposisi, isi):
    return [b for b in isi if b not in komposisi]


def skor_proses(benar, total):
    """Poin dari tahap proses (kuis cara pembuatan)."""
    if total <= 0:
        return BOBOT_PROSES
    return benar / total * BOBOT_PROSES


def nilai_total(minuman, layers, proses_benar, proses_total):
    """Menggabungkan 4 aspek penilaian menjadi satu dictionary."""
    isi = agregasi_isi(layers)
    s_takaran, rincian = skor_takaran(minuman.komposisi, isi)
    s_urutan, urutan_pemain = skor_urutan(minuman.urutan, isi)
    salah = cari_bahan_salah(minuman.komposisi, isi)
    if len(isi) == 0:
        s_bahan = 0
    else:
        s_bahan = max(0, BOBOT_BAHAN - 5 * len(salah))
    s_proses = skor_proses(proses_benar, proses_total)
    total = round(s_takaran + s_urutan + s_bahan + s_proses)
    return {"total": total, "takaran": round(s_takaran),
            "urutan": round(s_urutan), "bahan": s_bahan,
            "proses": round(s_proses), "proses_benar": proses_benar,
            "proses_total": proses_total, "rincian": rincian,
            "urutan_pemain": urutan_pemain, "salah": salah}


def tentukan_bintang(skor):
    if skor >= BATAS_BINTANG[0]:                      # MODUL 2: if-elif-else
        return 3, "Sempurna"
    elif skor >= BATAS_BINTANG[1]:
        return 2, "Bagus"
    elif skor >= BATAS_BINTANG[2]:
        return 1, "Cukup"
    else:
        return 0, "Gagal"

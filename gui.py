"""
gui.py  --  MODUL 8: GUI Programming (Tkinter)  [modul wajib]
Setiap bagian layar dibuat sebagai class sendiri:
  LayarAwal, AvatarCanvas, PanelPelanggan, PanelRacik, PanelCangkir,
  PapanHasil, TabResep, JendelaProses, dan AplikasiBarista (penghubung).
"""
import tkinter as tk
from tkinter import ttk, messagebox

from data import (DATA_BAHAN, DAFTAR_BAHAN, PENGALI_LEVEL, NAMA_PROGRAM,
                  NAMA_KEDAI, KAPASITAS_CANGKIR_ML, MAKS_LAYER,
                  BOBOT_TAKARAN, BOBOT_URUTAN, BOBOT_BAHAN, BOBOT_PROSES,
                  WAKTU_SULIT, WARNA_BG, WARNA_PANEL, WARNA_TEKS,
                  WARNA_AKSEN)
from logika import format_rupiah
from permainan import Permainan


def buat_panel(induk, judul):
    return tk.LabelFrame(induk, text=judul, bg=WARNA_PANEL, fg=WARNA_AKSEN,
                         font=("Segoe UI", 10, "bold"), padx=8, pady=6)


# =====================================================================
# Layar awal: input nama barista
# =====================================================================
class LayarAwal(tk.Frame):
    def __init__(self, induk, cmd_mulai):
        super().__init__(induk, bg=WARNA_BG)
        self.cmd_mulai = cmd_mulai
        self.var_nama = tk.StringVar()

        kotak = tk.Frame(self, bg=WARNA_BG)
        kotak.place(relx=0.5, rely=0.45, anchor="center")
        tk.Label(kotak, text=NAMA_PROGRAM, bg=WARNA_BG, fg=WARNA_AKSEN,
                 font=("Segoe UI", 44, "bold")).pack()
        tk.Label(kotak, text="Simulasi Barista Edukatif  -  " + NAMA_KEDAI,
                 bg=WARNA_BG, fg=WARNA_TEKS,
                 font=("Segoe UI", 12, "italic")).pack(pady=(0, 24))
        tk.Label(kotak, text="Siapa nama barista-nya?", bg=WARNA_BG,
                 fg=WARNA_TEKS, font=("Segoe UI", 12)).pack()
        self.entry = tk.Entry(kotak, textvariable=self.var_nama, width=26,
                              font=("Segoe UI", 14), justify="center")
        self.entry.pack(pady=8)
        self.entry.bind("<Return>", self.mulai)
        tk.Button(kotak, text="Mulai Shift", command=self.mulai,
                  bg=WARNA_AKSEN, fg="#1e1410",
                  font=("Segoe UI", 12, "bold"), padx=20).pack(pady=6)

    def mulai(self, event=None):
        nama = self.var_nama.get().strip()
        if nama == "":                                # MODUL 2: if
            nama = "Barista"
        self.cmd_mulai(nama)

    def reset(self):
        self.var_nama.set("")
        self.entry.focus_set()


# =====================================================================
# Avatar pelanggan (digambar dengan Canvas)
# =====================================================================
class AvatarCanvas(tk.Canvas):
    def __init__(self, induk):
        super().__init__(induk, width=130, height=130, bg=WARNA_PANEL,
                         highlightthickness=0)
        self.gambar(None)

    def gambar(self, avatar, mood="netral"):
        self.delete("all")
        if avatar is None:
            self.create_text(65, 65, text="?", fill=WARNA_TEKS,
                             font=("Segoe UI", 44, "bold"))
            return
        kulit, rambut = avatar["kulit"], avatar["rambut"]
        ak = avatar["aksesori"]

        # aksesori yang berada di belakang kepala
        if ak == "telinga_lancip":
            self.create_polygon(30, 58, 6, 40, 32, 76, fill=kulit, outline="")
            self.create_polygon(100, 58, 124, 40, 98, 76, fill=kulit,
                                outline="")
        elif ak == "sirip":
            self.create_oval(10, 58, 36, 88, fill="#3fc1c9", outline="")
            self.create_oval(94, 58, 120, 88, fill="#3fc1c9", outline="")
        elif ak == "antena":
            self.create_line(50, 36, 38, 8, fill=kulit, width=3)
            self.create_line(80, 36, 92, 8, fill=kulit, width=3)
            self.create_oval(32, 2, 44, 14, fill="#ffd166", outline="")
            self.create_oval(86, 2, 98, 14, fill="#ffd166", outline="")
        elif ak == "tanduk":
            self.create_polygon(40, 42, 32, 12, 56, 34, fill="#e8dcc0",
                                outline="")
            self.create_polygon(90, 42, 98, 12, 74, 34, fill="#e8dcc0",
                                outline="")
        elif ak == "telinga_hewan":
            self.create_polygon(34, 44, 38, 8, 60, 32, fill=rambut,
                                outline="")
            self.create_polygon(96, 44, 92, 8, 70, 32, fill=rambut,
                                outline="")

        # kepala + rambut
        self.create_oval(27, 32, 103, 108, fill=kulit, outline="")
        self.create_arc(25, 26, 105, 92, start=0, extent=180, fill=rambut,
                        outline="", style="chord")

        # aksesori di depan kepala
        if ak == "hantu":
            self.create_oval(45, 12, 85, 26, outline="#fff7a8", width=3)
        elif ak == "topi_penyihir":
            self.create_polygon(40, 40, 66, 0, 92, 40, fill="#4b2a7a",
                                outline="")
            self.create_rectangle(28, 36, 104, 44, fill="#4b2a7a",
                                  outline="")
        elif ak == "topi_jenggot":
            self.create_polygon(36, 40, 65, 2, 94, 40, fill="#a83a2e",
                                outline="")
            self.create_polygon(40, 82, 90, 82, 65, 128, fill="#e8dcc0",
                                outline="")
        elif ak == "jenggot":
            self.create_polygon(38, 84, 92, 84, 65, 126, fill=rambut,
                                outline="")

        # mata
        self.create_oval(48, 62, 56, 70, fill="#1a1a1a", outline="")
        self.create_oval(74, 62, 82, 70, fill="#1a1a1a", outline="")

        # mulut sesuai suasana hati
        if mood == "senang":
            self.create_arc(50, 76, 80, 98, start=200, extent=140,
                            style="arc", outline="#1a1a1a", width=3)
        elif mood == "sedih":
            self.create_arc(50, 88, 80, 108, start=20, extent=140,
                            style="arc", outline="#1a1a1a", width=3)
        else:
            self.create_line(55, 92, 75, 92, fill="#1a1a1a", width=3)

        if ak == "taring":
            self.create_polygon(56, 92, 61, 92, 58, 101, fill="white",
                                outline="")
            self.create_polygon(69, 92, 74, 92, 71, 101, fill="white",
                                outline="")


# =====================================================================
# Panel-panel utama
# =====================================================================
class PanelPelanggan(tk.LabelFrame):
    def __init__(self, induk, cmd_panggil, cmd_level):
        super().__init__(induk, text="Pelanggan", bg=WARNA_PANEL,
                         fg=WARNA_AKSEN, font=("Segoe UI", 10, "bold"),
                         padx=8, pady=6)
        self.var_nama = tk.StringVar(value="(belum ada pelanggan)")
        self.var_dialog = tk.StringVar()
        self.var_catatan = tk.StringVar(value="-")
        self.var_level = tk.StringVar(value="Normal")
        self.var_waktu = tk.StringVar(value="Tanpa batas waktu")

        atas = tk.Frame(self, bg=WARNA_PANEL)
        atas.pack(fill="x")
        self.avatar = AvatarCanvas(atas)
        self.avatar.pack(side="left")
        info = tk.Frame(atas, bg=WARNA_PANEL)
        info.pack(side="left", fill="both", expand=True, padx=8)
        tk.Label(info, textvariable=self.var_nama, bg=WARNA_PANEL,
                 fg=WARNA_TEKS, font=("Segoe UI", 12, "bold"),
                 wraplength=200, justify="left").pack(anchor="w")
        self.lbl_waktu = tk.Label(info, textvariable=self.var_waktu,
                                  bg=WARNA_PANEL, fg=WARNA_TEKS,
                                  font=("Consolas", 13, "bold"))
        self.lbl_waktu.pack(anchor="w", pady=10)

        tk.Label(self, textvariable=self.var_dialog, bg=WARNA_PANEL,
                 fg=WARNA_TEKS, font=("Segoe UI", 10, "italic"),
                 wraplength=330, justify="left", height=5,
                 anchor="nw").pack(fill="x", pady=4)
        tk.Label(self, text="Catatan pesanan:", bg=WARNA_PANEL,
                 fg=WARNA_AKSEN, font=("Segoe UI", 10, "bold")).pack(
            anchor="w")
        tk.Label(self, textvariable=self.var_catatan, bg=WARNA_PANEL,
                 fg=WARNA_TEKS, wraplength=330, justify="left", height=7,
                 anchor="nw").pack(fill="x")

        baris = tk.Frame(self, bg=WARNA_PANEL)
        baris.pack(fill="x", pady=4)
        tk.Label(baris, text="Level:", bg=WARNA_PANEL,
                 fg=WARNA_TEKS).pack(side="left")
        for nama in PENGALI_LEVEL:                    # MODUL 3: for
            tk.Radiobutton(baris, text=nama, value=nama,
                           variable=self.var_level, command=cmd_level,
                           bg=WARNA_PANEL, fg=WARNA_TEKS,
                           selectcolor=WARNA_BG,
                           activebackground=WARNA_PANEL,
                           activeforeground=WARNA_TEKS).pack(side="left",
                                                             padx=4)
        tk.Button(self, text="Panggil Pelanggan Berikutnya",
                  command=cmd_panggil, bg=WARNA_AKSEN, fg="#1e1410",
                  font=("Segoe UI", 10, "bold")).pack(fill="x", pady=(6, 0))

    def tampilkan(self, nama, dialog, catatan, avatar=None, mood="netral"):
        self.var_nama.set(nama)
        self.var_dialog.set(dialog)
        self.var_catatan.set(catatan)
        self.avatar.gambar(avatar, mood)

    def set_waktu(self, teks, mendesak=False):
        self.var_waktu.set(teks)
        if mendesak:
            self.lbl_waktu.config(fg="#ff6b5a")
        else:
            self.lbl_waktu.config(fg=WARNA_TEKS)


class PanelRacik(tk.LabelFrame):
    def __init__(self, induk, cmd_tambah, cmd_batal, cmd_kosong, cmd_sajikan):
        super().__init__(induk, text="Meja Racik", bg=WARNA_PANEL,
                         fg=WARNA_AKSEN, font=("Segoe UI", 10, "bold"),
                         padx=8, pady=6)
        self.var_bahan = tk.StringVar(value=DAFTAR_BAHAN[0])
        self.var_jumlah = tk.StringVar(value="30")

        tk.Label(self, text="Pilih bahan:", bg=WARNA_PANEL,
                 fg=WARNA_TEKS).pack(anchor="w")
        cmb = ttk.Combobox(self, textvariable=self.var_bahan,
                           values=DAFTAR_BAHAN, state="readonly")
        cmb.pack(fill="x")
        cmb.bind("<<ComboboxSelected>>", self.perbarui_satuan)

        baris = tk.Frame(self, bg=WARNA_PANEL)
        baris.pack(fill="x", pady=4)
        tk.Label(baris, text="Jumlah:", bg=WARNA_PANEL,
                 fg=WARNA_TEKS).pack(side="left")
        ttk.Spinbox(baris, from_=0, to=300, increment=5, width=7,
                    textvariable=self.var_jumlah).pack(side="left", padx=6)
        self.lbl_satuan = tk.Label(baris, text="ml", bg=WARNA_PANEL,
                                   fg=WARNA_TEKS)
        self.lbl_satuan.pack(side="left")

        tk.Button(self, text="Tuang ke Cangkir",
                  command=cmd_tambah).pack(fill="x", pady=2)
        tk.Button(self, text="Batalkan Tuangan Teratas",
                  command=cmd_batal).pack(fill="x", pady=2)
        tk.Button(self, text="Kosongkan Cangkir",
                  command=cmd_kosong).pack(fill="x", pady=2)

        tk.Label(self, text="Isi cangkir (atas ke bawah):", bg=WARNA_PANEL,
                 fg=WARNA_AKSEN).pack(anchor="w", pady=(6, 0))
        self.lst = tk.Listbox(self, height=8, bg=WARNA_BG, fg=WARNA_TEKS,
                              font=("Consolas", 10),
                              selectbackground=WARNA_AKSEN)
        self.lst.pack(fill="both", expand=True)
        tk.Button(self, text="SAJIKAN!", command=cmd_sajikan,
                  bg="#4f8a4b", fg="white",
                  font=("Segoe UI", 11, "bold")).pack(fill="x", pady=(6, 0))

    def perbarui_satuan(self, event=None):
        self.lbl_satuan.config(text=DATA_BAHAN[self.var_bahan.get()][0])

    def ambil_input(self):
        """Return (nama_bahan, jumlah); jumlah None jika input salah."""
        try:
            jumlah = int(self.var_jumlah.get())
        except ValueError:
            jumlah = None
        return self.var_bahan.get(), jumlah

    def isi_daftar(self, layers):
        self.lst.delete(0, tk.END)
        for i in range(len(layers) - 1, -1, -1):
            nama, jumlah = layers[i]
            penanda = "TOP> " if i == len(layers) - 1 else "     "
            self.lst.insert(tk.END, "{}{} - {} {}".format(
                penanda, nama, jumlah, DATA_BAHAN[nama][0]))


class PanelCangkir(tk.LabelFrame):
    def __init__(self, induk):
        super().__init__(induk, text="Cangkir", bg=WARNA_PANEL,
                         fg=WARNA_AKSEN, font=("Segoe UI", 10, "bold"),
                         padx=8, pady=6)
        self.canvas = tk.Canvas(self, width=230, height=300, bg=WARNA_BG,
                                highlightthickness=0)
        self.canvas.pack()
        self.lbl = tk.Label(self, bg=WARNA_PANEL, fg=WARNA_TEKS)
        self.lbl.pack()

    def gambar(self, layers, total):
        c = self.canvas
        c.delete("all")
        x1, x2, dasar, tinggi = 50, 170, 270, 220
        y = dasar
        for nama, jumlah in layers:
            h = max(3, jumlah / KAPASITAS_CANGKIR_ML * tinggi)
            c.create_rectangle(x1 + 2, y - h, x2 - 2, y,
                               fill=DATA_BAHAN[nama][1], outline="")
            y -= h
        c.create_rectangle(x1, dasar - tinggi, x2, dasar,
                           outline=WARNA_TEKS, width=3)
        c.create_arc(x2 - 6, dasar - tinggi + 40, x2 + 40, dasar - 60,
                     start=-90, extent=180, style="arc",
                     outline=WARNA_TEKS, width=3)
        c.create_rectangle(x1 - 20, dasar + 4, x2 + 20, dasar + 12,
                           fill=WARNA_AKSEN, outline="")
        self.lbl.config(text="Isi: {} / {} ml  |  Tuangan: {} / {}".format(
            total, KAPASITAS_CANGKIR_ML, len(layers), MAKS_LAYER))


class PapanHasil(tk.LabelFrame):
    def __init__(self, induk):
        super().__init__(induk, text="Papan Penilaian & Edukasi",
                         bg=WARNA_PANEL, fg=WARNA_AKSEN,
                         font=("Segoe UI", 10, "bold"), padx=8, pady=6)
        self.txt = tk.Text(self, height=8, bg=WARNA_BG, fg=WARNA_TEKS,
                           wrap="word", font=("Consolas", 10),
                           state="disabled")
        sb = ttk.Scrollbar(self, command=self.txt.yview)
        self.txt.configure(yscrollcommand=sb.set)
        sb.pack(side="right", fill="y")
        self.txt.pack(side="left", fill="both", expand=True)
        self.txt.tag_configure("judul", foreground=WARNA_AKSEN,
                               font=("Consolas", 11, "bold"))
        self.txt.tag_configure("baik", foreground="#7fd37a")
        self.txt.tag_configure("buruk", foreground="#ff8a7a")

    def tulis(self, teks, tag=None):
        self.txt.config(state="normal")
        self.txt.insert(tk.END, teks, tag)
        self.txt.config(state="disabled")

    def bersihkan(self):
        self.txt.config(state="normal")
        self.txt.delete("1.0", tk.END)
        self.txt.config(state="disabled")

    def tampilkan_hasil(self, h):
        m, n = h["minuman"], h["nilai"]
        b = h["bintang"]
        self.bersihkan()
        self.tulis("=== Hasil: {} ===\n".format(m.nama), "judul")
        if h["waktu_habis"]:
            self.tulis("WAKTU HABIS! Skor dikurangi 30%.\n", "buruk")
        self.tulis("Skor {}/100  [{}{}]  {}\n".format(
            n["total"], "*" * b, "-" * (3 - b), h["label"]),
            "baik" if b >= 2 else "buruk")
        self.tulis("  Takaran {}/{} | Urutan {}/{} | Bahan {}/{} | "
                   "Proses {}/{}\n\n".format(
                       n["takaran"], BOBOT_TAKARAN, n["urutan"],
                       BOBOT_URUTAN, n["bahan"], BOBOT_BAHAN, n["proses"],
                       BOBOT_PROSES))
        self.tulis("Tahap proses: {} dari {} benar\n\n".format(
            n["proses_benar"], n["proses_total"]),
            "baik" if n["proses_benar"] == n["proses_total"] else "buruk")
        self.tulis("Rincian takaran:\n", "judul")
        for bahan, diberi, target, status in n["rincian"]:
            self.tulis("  - {}: kamu {} / target {} {} -> {}\n".format(
                bahan, diberi, target, DATA_BAHAN[bahan][0], status),
                "baik" if status == "tepat" else "buruk")
        for bahan in n["salah"]:
            self.tulis("  - {}: TIDAK ada di resep ini!\n".format(bahan),
                       "buruk")
        self.tulis("\nUrutan resep : " + " > ".join(m.urutan) + "\n")
        self.tulis("Urutanmu     : " + " > ".join(n["urutan_pemain"]) + "\n")
        self.tulis("\nCara pembuatan yang benar:\n", "judul")
        for no, langkah in enumerate(m.langkah, start=1):
            self.tulis("  {}. {}\n".format(no, langkah))
        if h["latihan"]:
            self.tulis("\n(Mode latihan: uang & reputasi tidak berubah.)\n",
                       "judul")
        else:
            self.tulis("\nPembayaran: {} + tip {}  |  Reputasi {:+d}\n".format(
                format_rupiah(h["pendapatan"]), format_rupiah(h["tip"]),
                h["d_rep"]), "judul")


class TabResep(ttk.Frame):
    def __init__(self, induk, daftar_minuman, cmd_latihan):
        super().__init__(induk)
        self.minuman = daftar_minuman
        self.nama = list(daftar_minuman.keys())
        self.cmd_latihan = cmd_latihan
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        kiri = buat_panel(self, "Daftar Minuman")
        kiri.grid(row=0, column=0, sticky="ns", padx=4, pady=4)
        self.lst = tk.Listbox(kiri, width=22, height=16,
                              exportselection=False, bg=WARNA_BG,
                              fg=WARNA_TEKS, selectbackground=WARNA_AKSEN,
                              font=("Segoe UI", 11))
        self.lst.pack(fill="y", expand=True)
        for n in self.nama:
            self.lst.insert(tk.END, n)
        self.lst.bind("<<ListboxSelect>>", self.tampilkan)

        kanan = buat_panel(self, "Detail Resep")
        kanan.grid(row=0, column=1, sticky="nsew", padx=4, pady=4)
        self.lbl_judul = tk.Label(kanan, text="Pilih minuman di kiri",
                                  bg=WARNA_PANEL, fg=WARNA_AKSEN,
                                  font=("Segoe UI", 16, "bold"))
        self.lbl_judul.pack(anchor="w")
        self.lbl_meta = tk.Label(kanan, text="", bg=WARNA_PANEL,
                                 fg=WARNA_TEKS, justify="left",
                                 wraplength=700)
        self.lbl_meta.pack(anchor="w", pady=4)

        self.tree = ttk.Treeview(kanan, columns=("bahan", "takaran", "urut"),
                                 show="headings", height=5)
        self.tree.heading("bahan", text="Bahan")
        self.tree.heading("takaran", text="Takaran")
        self.tree.heading("urut", text="Urutan tuang")
        self.tree.column("bahan", width=200)
        self.tree.column("takaran", width=120, anchor="center")
        self.tree.column("urut", width=120, anchor="center")
        self.tree.pack(fill="x")

        tk.Label(kanan, text="Cara pembuatan:", bg=WARNA_PANEL,
                 fg=WARNA_AKSEN, font=("Segoe UI", 11, "bold")).pack(
            anchor="w", pady=(8, 0))
        self.txt = tk.Text(kanan, height=11, bg=WARNA_BG, fg=WARNA_TEKS,
                           wrap="word", state="disabled",
                           font=("Segoe UI", 10))
        self.txt.pack(fill="both", expand=True)
        tk.Button(kanan, text="Latihan membuat minuman ini",
                  command=self.latihan, bg=WARNA_AKSEN, fg="#1e1410",
                  font=("Segoe UI", 10, "bold")).pack(fill="x", pady=(6, 0))

    def terpilih(self):
        pilihan = self.lst.curselection()
        if not pilihan:
            return None
        return self.nama[pilihan[0]]

    def tampilkan(self, event=None):
        nama = self.terpilih()
        if nama is None:
            return
        m = self.minuman[nama]
        self.lbl_judul.config(text=m.nama)
        self.lbl_meta.config(
            text="{}\nSuhu: {}\nHarga jual: {}   |   Total volume: {} "
                 "ml/g".format(m.deskripsi, m.suhu(),
                               format_rupiah(m.harga_jual()),
                               m.total_volume()))
        for baris in self.tree.get_children():
            self.tree.delete(baris)
        for bahan, takaran in m.komposisi.items():
            self.tree.insert("", tk.END, values=(
                bahan, "{} {}".format(takaran, DATA_BAHAN[bahan][0]),
                m.urutan.index(bahan) + 1))
        self.txt.config(state="normal")
        self.txt.delete("1.0", tk.END)
        for no, langkah in enumerate(m.langkah, start=1):
            self.txt.insert(tk.END, "{}. {}\n".format(no, langkah))
        self.txt.insert(tk.END, "\nTahap proses yang akan ditanyakan:\n")
        for tahap in m.proses:
            self.txt.insert(tk.END, "- {}\n".format(tahap["judul"]))
        self.txt.config(state="disabled")

    def latihan(self):
        nama = self.terpilih()
        if nama is None:
            messagebox.showinfo("Pilih resep", "Pilih minuman dulu.")
            return
        self.cmd_latihan(nama)


# =====================================================================
# Jendela tahap proses (kuis cara pembuatan)
# =====================================================================
class JendelaProses(tk.Toplevel):
    def __init__(self, induk, nama_minuman, daftar_tahap):
        super().__init__(induk)
        self.title("Tahap Proses - " + nama_minuman)
        self.configure(bg=WARNA_PANEL, padx=18, pady=14)
        self.geometry("580x440+{}+{}".format(induk.winfo_x() + 250,
                                             induk.winfo_y() + 120))
        self.transient(induk)
        self.protocol("WM_DELETE_WINDOW", self.abaikan)
        try:
            self.grab_set()
        except tk.TclError:
            pass

        self.tahap = daftar_tahap
        self.indeks = 0
        self.benar = 0                   # hasil akhir: jumlah jawaban benar
        self.sudah_jawab = False
        self.var_pilih = tk.IntVar(value=-1)

        self.lbl_judul = tk.Label(self, bg=WARNA_PANEL, fg=WARNA_AKSEN,
                                  font=("Segoe UI", 14, "bold"), anchor="w")
        self.lbl_judul.pack(fill="x")
        self.lbl_tanya = tk.Label(self, bg=WARNA_PANEL, fg=WARNA_TEKS,
                                  font=("Segoe UI", 11), wraplength=530,
                                  justify="left", anchor="w")
        self.lbl_tanya.pack(fill="x", pady=8)

        self.radios = []
        for i in range(3):                            # MODUL 3: for
            r = tk.Radiobutton(self, variable=self.var_pilih, value=i,
                               bg=WARNA_PANEL, fg=WARNA_TEKS,
                               selectcolor=WARNA_BG,
                               activebackground=WARNA_PANEL,
                               activeforeground=WARNA_TEKS, wraplength=500,
                               justify="left", anchor="w",
                               font=("Segoe UI", 10))
            r.pack(fill="x", pady=2)
            self.radios.append(r)

        self.lbl_umpan = tk.Label(self, bg=WARNA_PANEL, fg=WARNA_TEKS,
                                  font=("Segoe UI", 10), wraplength=530,
                                  justify="left", anchor="nw", height=6)
        self.lbl_umpan.pack(fill="x", pady=8)
        self.btn = tk.Button(self, text="Jawab", command=self.aksi,
                             bg=WARNA_AKSEN, fg="#1e1410",
                             font=("Segoe UI", 11, "bold"))
        self.btn.pack(fill="x")
        self.tampilkan_tahap()

    def abaikan(self):
        pass                             # jendela tidak bisa ditutup manual

    def tutup_paksa(self):
        self.destroy()

    def tampilkan_tahap(self):
        t = self.tahap[self.indeks]
        self.lbl_judul.config(text="Tahap {} dari {}: {}".format(
            self.indeks + 1, len(self.tahap), t["judul"]))
        self.lbl_tanya.config(text=t["tanya"])
        for i in range(3):
            self.radios[i].config(text=t["pilihan"][i], state="normal")
        self.var_pilih.set(-1)
        self.lbl_umpan.config(text="", fg=WARNA_TEKS)
        self.btn.config(text="Jawab")
        self.sudah_jawab = False

    def aksi(self):
        if not self.sudah_jawab:
            pilihan = self.var_pilih.get()
            if pilihan < 0:
                messagebox.showinfo("Pilih jawaban",
                                    "Pilih salah satu jawaban dulu.",
                                    parent=self)
                return
            t = self.tahap[self.indeks]
            if pilihan == t["benar"]:
                self.benar += 1
                self.lbl_umpan.config(fg="#7fd37a",
                                      text="Benar! " + t["penjelasan"])
            else:
                self.lbl_umpan.config(
                    fg="#ff8a7a",
                    text="Kurang tepat. Jawaban yang benar: {}\n{}".format(
                        t["pilihan"][t["benar"]], t["penjelasan"]))
            for r in self.radios:
                r.config(state="disabled")
            self.sudah_jawab = True
            if self.indeks == len(self.tahap) - 1:
                self.btn.config(text="Selesai")
            else:
                self.btn.config(text="Lanjut")
        else:
            self.indeks += 1
            if self.indeks >= len(self.tahap):
                self.destroy()
            else:
                self.tampilkan_tahap()


# =====================================================================
# Aplikasi utama: menghubungkan GUI dengan objek Permainan
# =====================================================================
class AplikasiBarista:
    def __init__(self, root):
        self.root = root
        root.title(NAMA_PROGRAM + " - " + NAMA_KEDAI)
        root.geometry("1180x840")
        root.configure(bg=WARNA_BG)

        self.game = None
        self.frame_utama = None
        self.jendela_proses = None
        self._timer_id = None
        self.sisa_waktu = 0
        self._waktu_tertunda = False

        self._susun_style()
        self.layar_awal = LayarAwal(root, self.mulai_permainan)
        self.layar_awal.pack(fill="both", expand=True)
        self.layar_awal.reset()

    def _susun_style(self):
        s = ttk.Style()
        s.theme_use("clam")
        s.configure("TFrame", background=WARNA_BG)
        s.configure("TNotebook", background=WARNA_BG, borderwidth=0)
        s.configure("TNotebook.Tab", background=WARNA_PANEL,
                    foreground=WARNA_TEKS, padding=(14, 6))
        s.map("TNotebook.Tab", background=[("selected", WARNA_AKSEN)],
              foreground=[("selected", "#1e1410")])
        s.configure("Treeview", background=WARNA_PANEL,
                    fieldbackground=WARNA_PANEL, foreground=WARNA_TEKS,
                    rowheight=24)
        s.configure("Treeview.Heading", background=WARNA_AKSEN,
                    foreground="#1e1410")

    # ---------------- membangun layar ----------------
    def mulai_permainan(self, nama):
        self.layar_awal.pack_forget()
        self.game = Permainan(nama)
        self.frame_utama = tk.Frame(self.root, bg=WARNA_BG)
        self.frame_utama.pack(fill="both", expand=True)
        self._bangun_utama(self.frame_utama)
        self.game.mulai_hari()
        self.panel_pelanggan.tampilkan(
            "(belum ada pelanggan)",
            "Selamat datang, {}! Hari ke-1 dimulai. Klik tombol untuk "
            "memanggil pelanggan.".format(nama), "-")
        self.segarkan()

    def kembali_ke_awal(self):
        self.hentikan_timer()
        if self.frame_utama is not None:
            self.frame_utama.destroy()
            self.frame_utama = None
        self.game = None
        self.layar_awal.pack(fill="both", expand=True)
        self.layar_awal.reset()

    def _bangun_utama(self, induk):
        self.lbl_header = tk.Label(induk, bg=WARNA_PANEL, fg=WARNA_AKSEN,
                                   font=("Segoe UI", 12, "bold"), anchor="w",
                                   padx=12, pady=8)
        self.lbl_header.pack(fill="x")
        nb = ttk.Notebook(induk)
        nb.pack(fill="both", expand=True, padx=8, pady=8)
        self.notebook = nb
        self.tab_game = ttk.Frame(nb)
        self.tab_resep = TabResep(nb, self.game.minuman, self.latihan)
        tab_info = ttk.Frame(nb)
        nb.add(self.tab_game, text="  Kedai (Game)  ")
        nb.add(self.tab_resep, text="  Buku Resep  ")
        nb.add(tab_info, text="  Tentang Program  ")
        self._isi_tab_game()
        self._isi_tab_info(tab_info)

    def _isi_tab_game(self):
        f = self.tab_game
        f.columnconfigure(0, weight=3)
        f.columnconfigure(1, weight=3)
        f.columnconfigure(2, weight=2)
        f.rowconfigure(0, weight=3)
        f.rowconfigure(1, weight=2)
        self.panel_pelanggan = PanelPelanggan(f, self.panggil,
                                              self.ganti_level)
        self.panel_racik = PanelRacik(f, self.tambah, self.batalkan,
                                      self.kosongkan, self.sajikan)
        self.panel_cangkir = PanelCangkir(f)
        self.papan = PapanHasil(f)
        self.panel_pelanggan.grid(row=0, column=0, sticky="nsew", padx=4,
                                  pady=4)
        self.panel_racik.grid(row=0, column=1, sticky="nsew", padx=4, pady=4)
        self.panel_cangkir.grid(row=0, column=2, sticky="nsew", padx=4,
                                pady=4)
        self.papan.grid(row=1, column=0, columnspan=3, sticky="nsew",
                        padx=4, pady=4)

    def _isi_tab_info(self, induk):
        teks = (
            NAMA_PROGRAM + " - Simulasi Barista Edukatif\n\n"
            "Cara bermain:\n"
            "1. Klik 'Panggil Pelanggan Berikutnya', baca dialognya.\n"
            "2. Jawab kuis TAHAP PROSES (cara membuat kopi) yang muncul.\n"
            "3. Pilih bahan + jumlah, klik 'Tuang ke Cangkir'. "
            "Urutan tuangan penting!\n"
            "4. Salah tuang? Klik 'Batalkan Tuangan Teratas'.\n"
            "5. Klik 'SAJIKAN!' untuk dinilai. Papan penilaian menjelaskan "
            "cara pembuatan yang benar.\n"
            "6. Lupa resep? Lihat tab 'Buku Resep' atau pakai tombol "
            "'Latihan'.\n\n"
            "Level (berlaku untuk pelanggan BERIKUTNYA):\n"
            "- Mudah  : takaran ditampilkan (uang x0.8)\n"
            "- Normal : hanya nama minuman\n"
            "- Sulit  : nama disembunyikan, ADA BATAS WAKTU {} detik, "
            "uang x1.5. Waktu habis = skor dikurangi 30%.\n\n"
            "Skor maks 100 = takaran {} + urutan {} + bahan {} + proses {}."
            "\nToleransi takaran +/- 10%.".format(
                WAKTU_SULIT, BOBOT_TAKARAN, BOBOT_URUTAN, BOBOT_BAHAN,
                BOBOT_PROSES))
        tk.Label(induk, text=teks, bg=WARNA_BG, fg=WARNA_TEKS,
                 justify="left", anchor="nw", font=("Segoe UI", 11),
                 padx=16, pady=16).pack(fill="both", expand=True)

    # ---------------- penyegaran tampilan ----------------
    def segarkan(self):
        c = self.game.cangkir
        self.panel_racik.isi_daftar(c.layers)
        self.panel_cangkir.gambar(c.layers, c.total_volume())
        self.panel_racik.perbarui_satuan()
        b = self.game.barista
        self.lbl_header.config(
            text="Barista: {}   |   Hari ke-{}   |   Uang: {}   |   "
                 "Reputasi: {}/100   |   Antrean: {} orang".format(
                     b.nama, self.game.hari, format_rupiah(b.uang),
                     b.reputasi, len(self.game.antrian)))

    # ---------------- timer (mode Sulit) ----------------
    def mulai_timer(self, detik):
        self.hentikan_timer()
        self.sisa_waktu = detik
        self._tick()

    def _tick(self):
        menit, detik = divmod(self.sisa_waktu, 60)
        self.panel_pelanggan.set_waktu(
            "Sisa waktu: {:02d}:{:02d}".format(menit, detik),
            self.sisa_waktu <= 15)
        if self.sisa_waktu <= 0:
            self._timer_id = None
            self.waktu_habis_event()
            return
        self.sisa_waktu -= 1
        self._timer_id = self.root.after(1000, self._tick)

    def hentikan_timer(self):
        if self._timer_id is not None:
            self.root.after_cancel(self._timer_id)
            self._timer_id = None
        if self.frame_utama is not None:
            self.panel_pelanggan.set_waktu("Tanpa batas waktu")

    def waktu_habis_event(self):
        if self.jendela_proses is not None:
            # tutup kuis dulu; penanganan dilanjutkan di buka_proses()
            self._waktu_tertunda = True
            self.jendela_proses.tutup_paksa()
        else:
            self.waktu_habis()

    def waktu_habis(self):
        messagebox.showwarning("Waktu habis!",
                               "Waktu pengerjaan habis. Pesanan otomatis "
                               "disajikan dengan penalti.")
        self.sajikan(waktu_habis=True)

    # ---------------- tahap proses ----------------
    def buka_proses(self):
        jendela = JendelaProses(self.root, self.game.target.nama,
                                self.game.daftar_tahap())
        self.jendela_proses = jendela
        self.root.wait_window(jendela)                # tunggu sampai ditutup
        self.jendela_proses = None
        self.game.catat_proses(jendela.benar)
        if self._waktu_tertunda:
            self._waktu_tertunda = False
            self.waktu_habis()

    # ---------------- event handler (tombol) ----------------
    def ganti_level(self):
        self.game.level = self.panel_pelanggan.var_level.get()

    def panggil(self):
        pesan = self.game.panggil()
        if pesan:
            messagebox.showinfo("Perhatian", pesan)
            return
        p = self.game.pelanggan
        self.panel_pelanggan.tampilkan(
            "{}  -  {} ({})".format(p.nama, p.ras, p.karakter),
            p.sapa() + p.dialog, self.game.catatan(), p.avatar)
        self.papan.bersihkan()
        self.segarkan()
        if self.game.waktu_batas is not None:
            self.mulai_timer(self.game.waktu_batas)
        else:
            self.hentikan_timer()
        self.buka_proses()

    def latihan(self, nama_minuman):
        pesan = self.game.mulai_latihan(nama_minuman)
        if pesan:
            messagebox.showinfo("Perhatian", pesan)
            return
        self.hentikan_timer()
        self.panel_pelanggan.tampilkan(
            "MODE LATIHAN",
            "Latihan membuat {}. Tidak ada risiko reputasi.".format(
                nama_minuman), self.game.catatan())
        self.papan.bersihkan()
        self.segarkan()
        self.notebook.select(self.tab_game)
        self.buka_proses()

    def tambah(self):
        if self.game.target is None:
            messagebox.showwarning("Belum ada pesanan",
                                   "Panggil pelanggan atau mulai latihan "
                                   "dulu.")
            return
        nama, jumlah = self.panel_racik.ambil_input()
        if jumlah is None:
            messagebox.showerror("Input salah",
                                 "Jumlah harus berupa bilangan bulat.")
            return
        pesan = self.game.cangkir.tambah(nama, jumlah)
        if pesan:
            messagebox.showwarning("Tidak bisa menuang", pesan)
        self.segarkan()

    def batalkan(self):
        if self.game.cangkir.batalkan() is None:
            messagebox.showinfo("Kosong", "Cangkir masih kosong.")
        self.segarkan()

    def kosongkan(self):
        self.game.cangkir.kosongkan()
        self.segarkan()

    def sajikan(self, waktu_habis=False):
        hasil, pesan = self.game.sajikan(waktu_habis)
        if pesan:
            messagebox.showwarning("Belum bisa disajikan", pesan)
            return
        self.hentikan_timer()
        self.papan.tampilkan_hasil(hasil)
        if not hasil["latihan"]:
            if hasil["nilai"]["total"] >= 70:
                mood = "senang"
            else:
                mood = "sedih"
            self.panel_pelanggan.var_dialog.set(hasil["reaksi"])
            self.panel_pelanggan.avatar.gambar(hasil["avatar"], mood)
        self.segarkan()
        if hasil["hari_selesai"]:
            self.akhir_hari()

    def akhir_hari(self):
        g = self.game
        rata = sum(g.skor_hari) / len(g.skor_hari) if g.skor_hari else 0
        messagebox.showinfo(
            "Laporan Harian",
            "Hari ke-{} selesai!\n\nPelanggan dilayani: {}\n"
            "Pendapatan hari ini: {}\nRata-rata skor: {:.1f}\n"
            "Total uang: {}\nReputasi: {}/100".format(
                g.hari, len(g.skor_hari), format_rupiah(g.pendapatan_hari),
                rata, format_rupiah(g.barista.uang), g.barista.reputasi))
        if g.barista.reputasi >= 80:
            komentar = "Kedaimu mulai terkenal di seluruh dunia fantasi!"
        elif g.barista.reputasi >= 40:
            komentar = "Lumayan. Terus berlatih ya!"
        else:
            komentar = "Reputasimu menurun. Pelajari lagi Buku Resep."
        if messagebox.askyesno("Lanjut?", komentar +
                               "\n\nMulai hari berikutnya?"):
            g.hari += 1
            g.mulai_hari()
            self.panel_pelanggan.tampilkan(
                "(belum ada pelanggan)",
                "Hari ke-{} dimulai. Ada {} pelanggan.".format(
                    g.hari, len(g.antrian)), "-")
            self.papan.bersihkan()
            self.segarkan()
        else:
            messagebox.showinfo("Terima kasih",
                                "Terima kasih sudah bermain, {}!".format(
                                    g.barista.nama))
            self.kembali_ke_awal()

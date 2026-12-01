"""
data.py  --  MODUL 1: Variabel, Tipe Data, dan Array
Semua konstanta dan data awal game disimpan di sini.
Tipe data yang dipakai: str, int, float, bool, tuple, list, dict.
"""

# ---------- Variabel / konstanta (str, int, float, tuple, dict) ----------
NAMA_PROGRAM = "Seduh Coffee"               # str
NAMA_KEDAI = "Kedai Kopi Larut Malam"      # str
KAPASITAS_CANGKIR_ML = 400                 # int
MAKS_LAYER = 8                             # int : maksimal jumlah tuangan
TOLERANSI = 0.10                           # float: selisih takaran yang masih "tepat"
PELANGGAN_PER_HARI = 4                     # int
BOBOT_TAKARAN = 45                         # int : poin maksimal takaran
BOBOT_URUTAN = 20                          # int : poin maksimal urutan
BOBOT_BAHAN = 10                           # int : poin maksimal kebenaran bahan
BOBOT_PROSES = 25                          # int : poin maksimal tahap proses
WAKTU_SULIT = 150                          # int : batas waktu (detik) mode Sulit
PENALTI_WAKTU = 0.7                        # float: skor dikali ini jika waktu habis
BATAS_BINTANG = (90, 70, 50)               # tuple: batas skor 3, 2, 1 bintang
PENGALI_LEVEL = {"Mudah": 0.8, "Normal": 1.0, "Sulit": 1.5}   # dict
BIAYA_ES = 2000                            # int : tambahan harga minuman dingin

WARNA_BG = "#1e1410"
WARNA_PANEL = "#2b1e17"
WARNA_TEKS = "#f2e6d8"
WARNA_AKSEN = "#c98b4b"

# ---------- Dictionary bahan: nama -> (satuan, warna di cangkir) ----------
DATA_BAHAN = {
    "Espresso":        ("ml", "#4a2c17"),
    "Air Panas":       ("ml", "#9ec9d9"),
    "Susu Panas":      ("ml", "#f5ead6"),
    "Busa Susu":       ("ml", "#fffaf0"),
    "Susu Dingin":     ("ml", "#fdf6ec"),
    "Sirup Cokelat":   ("ml", "#5b2e1a"),
    "Sirup Vanila":    ("ml", "#f0d98c"),
    "Sirup Gula Aren": ("ml", "#8a4b1f"),
    "Es Batu":         ("g",  "#cfeaf5"),
}
DAFTAR_BAHAN = list(DATA_BAHAN.keys())     # array / list

# ---------- Array (list) berisi dictionary: data resep ----------
DATA_RESEP = [
    {"nama": "Espresso", "harga": 18000, "dingin": False,
     "komposisi": {"Espresso": 30},
     "urutan": ["Espresso"],
     "langkah": ["Giling sekitar 9 g biji kopi dengan ukuran halus.",
                 "Tamping (padatkan) bubuk kopi di portafilter secara rata.",
                 "Ekstraksi bertekanan sekitar 9 bar selama 25-30 detik "
                 "sampai keluar 30 ml.",
                 "Sajikan segera selagi crema (lapisan emas) masih tebal."],
     "deskripsi": "Kopi pekat satu shot dengan crema keemasan.",
     "petunjuk": "Pekat, tanpa susu, tanpa gula, tanpa air."},
    {"nama": "Americano", "harga": 20000, "dingin": False,
     "komposisi": {"Air Panas": 150, "Espresso": 30},
     "urutan": ["Air Panas", "Espresso"],
     "langkah": ["Seduh 1 shot espresso (30 ml).",
                 "Isi cangkir dengan 150 ml air panas lebih dulu.",
                 "Tuang espresso ke atas air panas agar crema tidak rusak.",
                 "Aduk pelan, lalu sajikan."],
     "deskripsi": "Espresso yang diencerkan air panas; rasa lebih ringan.",
     "petunjuk": "Kopi hitam 'panjang', airnya jauh lebih banyak dari kopinya."},
    {"nama": "Latte", "harga": 28000, "dingin": False,
     "komposisi": {"Espresso": 30, "Susu Panas": 150, "Busa Susu": 20},
     "urutan": ["Espresso", "Susu Panas", "Busa Susu"],
     "langkah": ["Seduh 1 shot espresso (30 ml) ke dalam cangkir.",
                 "Panaskan susu dengan steam wand sampai sekitar 65 derajat C.",
                 "Tuang 150 ml susu panas ke atas espresso.",
                 "Tutup dengan 20 ml busa tipis (microfoam)."],
     "deskripsi": "Kopi susu lembut dengan busa tipis.",
     "petunjuk": "Lembut dan creamy, dominan susu panas, busa tipis saja."},
    {"nama": "Cappuccino", "harga": 27000, "dingin": False,
     "komposisi": {"Espresso": 30, "Susu Panas": 60, "Busa Susu": 60},
     "urutan": ["Espresso", "Susu Panas", "Busa Susu"],
     "langkah": ["Seduh 1 shot espresso (30 ml).",
                 "Steam susu sambil memasukkan udara agar berbusa tebal.",
                 "Tuang 60 ml susu panas.",
                 "Tambahkan 60 ml busa susu. Rasio 1 : 1 : 1."],
     "deskripsi": "Perbandingan sama besar antara kopi, susu, dan busa.",
     "petunjuk": "Sepertiga kopi, sepertiga susu, sepertiga busa."},
    {"nama": "Flat White", "harga": 30000, "dingin": False,
     "komposisi": {"Espresso": 60, "Susu Panas": 120},
     "urutan": ["Espresso", "Susu Panas"],
     "langkah": ["Seduh 2 shot espresso (60 ml).",
                 "Steam susu sampai halus (microfoam, tanpa busa tebal).",
                 "Tuang 120 ml susu halus ke atas espresso.",
                 "Sajikan di cangkir kecil agar rasa kopi tetap kuat."],
     "deskripsi": "Dua shot espresso dengan susu halus tanpa busa tebal.",
     "petunjuk": "Kopi kuat (dua shot), susu halus, tanpa busa tebal."},
    {"nama": "Mocha", "harga": 32000, "dingin": False,
     "komposisi": {"Sirup Cokelat": 20, "Espresso": 30, "Susu Panas": 120,
                   "Busa Susu": 20},
     "urutan": ["Sirup Cokelat", "Espresso", "Susu Panas", "Busa Susu"],
     "langkah": ["Tuang 20 ml sirup cokelat ke dasar cangkir.",
                 "Seduh 1 shot espresso (30 ml) langsung ke atas sirup.",
                 "Aduk sampai cokelat larut, tambah 120 ml susu panas.",
                 "Tutup dengan 20 ml busa susu."],
     "deskripsi": "Kopi susu dengan rasa cokelat.",
     "petunjuk": "Kopi, susu hangat, dan rasa cokelat manis."},
    {"nama": "Vanilla Latte", "harga": 30000, "dingin": False,
     "komposisi": {"Sirup Vanila": 15, "Espresso": 30, "Susu Panas": 150,
                   "Busa Susu": 20},
     "urutan": ["Sirup Vanila", "Espresso", "Susu Panas", "Busa Susu"],
     "langkah": ["Tuang 15 ml sirup vanila ke dasar cangkir.",
                 "Seduh 1 shot espresso (30 ml) ke atas sirup.",
                 "Tuang 150 ml susu panas.",
                 "Tutup dengan 20 ml busa susu."],
     "deskripsi": "Latte dengan aroma dan rasa manis vanila.",
     "petunjuk": "Seperti latte, tetapi manis dengan aroma bunga vanila."},
    {"nama": "Macchiato", "harga": 25000, "dingin": False,
     "komposisi": {"Espresso": 30, "Busa Susu": 10},
     "urutan": ["Espresso", "Busa Susu"],
     "langkah": ["Seduh 1 shot espresso (30 ml).",
                 "Siapkan sedikit busa susu.",
                 "Letakkan 10 ml busa di atas espresso sebagai 'noda' susu.",
                 "Sajikan di cangkir kecil."],
     "deskripsi": "Espresso yang 'dinodai' sedikit busa susu.",
     "petunjuk": "Kopi kecil, hanya diberi sedikit 'noda' busa di atasnya."},
    {"nama": "Es Kopi Susu", "harga": 24000, "dingin": True,
     "komposisi": {"Sirup Gula Aren": 20, "Es Batu": 100,
                   "Susu Dingin": 100, "Espresso": 30},
     "urutan": ["Sirup Gula Aren", "Es Batu", "Susu Dingin", "Espresso"],
     "langkah": ["Tuang 20 ml sirup gula aren ke dasar gelas.",
                 "Masukkan 100 g es batu.",
                 "Tuang 100 ml susu dingin.",
                 "Terakhir tuang 1 shot espresso (30 ml) agar terbentuk "
                 "lapisan cantik."],
     "deskripsi": "Kopi susu dingin dengan manis gula aren.",
     "petunjuk": "Dingin, ada es, susu, dan manis legit gula aren."},
]

# ---------- dict berisi dict: tahap proses (kuis cara pembuatan) ----------
# Tiap tahap: judul, pertanyaan, 3 pilihan, indeks jawaban benar, penjelasan.
TAHAP_PROSES = {
    "giling": {
        "judul": "Menggiling biji kopi",
        "tanya": "Seberapa halus gilingan yang tepat untuk espresso?",
        "pilihan": ["Kasar, seperti garam kasar",
                    "Halus, seperti gula pasir halus",
                    "Sangat halus, seperti tepung"],
        "benar": 1,
        "penjelasan": "Gilingan halus membuat air bertekanan mengekstraksi "
                      "rasa seimbang. Terlalu kasar: encer dan asam. "
                      "Terlalu halus: pahit dan menyumbat."},
    "tamping": {
        "judul": "Tamping bubuk kopi",
        "tanya": "Bagaimana cara tamping (memadatkan) bubuk kopi?",
        "pilihan": ["Dibiarkan longgar tanpa ditekan",
                    "Dipadatkan rata dengan tekanan sedang",
                    "Ditekan sekuat tenaga sampai miring"],
        "benar": 1,
        "penjelasan": "Bubuk yang padat dan rata membuat air mengalir "
                      "merata. Jika miring atau longgar, air mencari "
                      "jalan pintas dan hasilnya tidak seimbang."},
    "ekstraksi": {
        "judul": "Ekstraksi espresso",
        "tanya": "Berapa lama ekstraksi 1 shot espresso yang ideal?",
        "pilihan": ["Sekitar 5-10 detik",
                    "Sekitar 25-30 detik",
                    "Lebih dari 60 detik"],
        "benar": 1,
        "penjelasan": "Waktu 25-30 detik menghasilkan sekitar 30 ml "
                      "espresso dengan crema keemasan. Terlalu cepat "
                      "terasa asam, terlalu lama terasa pahit."},
    "air_panas": {
        "judul": "Suhu air panas",
        "tanya": "Berapa suhu air yang baik untuk Americano?",
        "pilihan": ["Sekitar 50 derajat C",
                    "Sekitar 90-93 derajat C",
                    "Air mendidih penuh, 100 derajat C"],
        "benar": 1,
        "penjelasan": "Air 90-93 derajat C menjaga rasa tetap bersih. Air "
                      "terlalu dingin membuat hambar, terlalu mendidih "
                      "membuat getir dan merusak crema."},
    "steam_susu": {
        "judul": "Memanaskan susu (steam)",
        "tanya": "Berapa suhu susu yang ideal setelah di-steam?",
        "pilihan": ["Sekitar 40 derajat C",
                    "Sekitar 60-70 derajat C",
                    "Di atas 90 derajat C sampai mendidih"],
        "benar": 1,
        "penjelasan": "Pada 60-70 derajat C susu terasa manis alami. Di "
                      "atas 80 derajat C protein susu rusak dan rasanya "
                      "gosong."},
    "microfoam": {
        "judul": "Teknik microfoam",
        "tanya": "Bagaimana membuat busa halus (microfoam)?",
        "pilihan": ["Masukkan udara sebentar di awal, lalu tenggelamkan "
                    "wand agar susu berputar",
                    "Masukkan udara terus sampai berbusa tebal",
                    "Tanpa steam, kocok susu dingin"],
        "benar": 0,
        "penjelasan": "Udara dimasukkan singkat, lalu susu diputar agar "
                      "gelembungnya halus dan menyatu dengan espresso."},
    "busa_tebal": {
        "judul": "Teknik busa tebal",
        "tanya": "Bagaimana membuat busa tebal untuk cappuccino?",
        "pilihan": ["Tenggelamkan wand penuh sejak awal",
                    "Biarkan ujung wand di permukaan lebih lama agar "
                    "banyak udara masuk",
                    "Jangan masukkan udara sama sekali"],
        "benar": 1,
        "penjelasan": "Cappuccino memerlukan lebih banyak udara supaya "
                      "lapisan busa tebal dan ringan."},
    "sirup": {
        "judul": "Menambahkan sirup",
        "tanya": "Kapan sirup sebaiknya dituang ke cangkir?",
        "pilihan": ["Paling akhir, sebagai topping",
                    "Di dasar cangkir, sebelum bahan lain",
                    "Setelah busa susu"],
        "benar": 1,
        "penjelasan": "Sirup di dasar akan tercampur saat espresso atau "
                      "susu dituang, sehingga rasa manis merata."},
    "es": {
        "judul": "Menyiapkan es",
        "tanya": "Kapan es batu dimasukkan pada kopi susu dingin?",
        "pilihan": ["Sebelum susu dan espresso dituang",
                    "Setelah semua bahan dituang",
                    "Es tidak diperlukan"],
        "benar": 0,
        "penjelasan": "Es dimasukkan lebih dulu agar susu dan espresso "
                      "langsung dingin dan membentuk lapisan yang rapi."},
}

# ---------- dict berisi list: tahap proses tiap minuman ----------
PROSES_RESEP = {
    "Espresso":      ["giling", "tamping", "ekstraksi"],
    "Americano":     ["giling", "ekstraksi", "air_panas"],
    "Latte":         ["ekstraksi", "steam_susu", "microfoam"],
    "Cappuccino":    ["ekstraksi", "steam_susu", "busa_tebal"],
    "Flat White":    ["tamping", "steam_susu", "microfoam"],
    "Mocha":         ["ekstraksi", "sirup", "steam_susu"],
    "Vanilla Latte": ["giling", "sirup", "steam_susu"],
    "Macchiato":     ["giling", "tamping", "ekstraksi"],
    "Es Kopi Susu":  ["ekstraksi", "sirup", "es"],
}

# ---------- Array (list) berisi dictionary: data pelanggan ----------
# Dialog sengaja tidak menyebut nama minuman (untuk level Sulit).
# "avatar" dipakai GUI untuk menggambar wajah di Canvas.
DATA_PELANGGAN = [
    {"nama": "Elara", "ras": "Peri Hutan", "karakter": "Ramah",
     "minuman": "Latte",
     "avatar": {"kulit": "#f2d3b8", "rambut": "#7ecb7a",
                "aksesori": "telinga_lancip"},
     "dialog": "Aku lelah setelah terbang seharian... Boleh minta kopi "
               "yang lembut dan creamy? Susunya yang banyak, busanya "
               "tipis saja."},
    {"nama": "Draven", "ras": "Vampir", "karakter": "Kritikus",
     "minuman": "Espresso",
     "avatar": {"kulit": "#e8e0ea", "rambut": "#1a1a2e",
                "aksesori": "taring"},
     "dialog": "Aku mau yang pekat. Tanpa susu, tanpa gula, tanpa air. "
               "Hanya kopi murni dalam cangkir kecil."},
    {"nama": "Bruno", "ras": "Manusia Serigala", "karakter": "Tergesa-gesa",
     "minuman": "Americano",
     "avatar": {"kulit": "#e0b48a", "rambut": "#6b6b6b",
                "aksesori": "telinga_hewan"},
     "dialog": "Bulan purnama sebentar lagi! Beri aku kopi hitam yang "
               "'panjang'. Air panasnya harus lebih banyak dari kopinya!"},
    {"nama": "Mira", "ras": "Hantu", "karakter": "Ramah",
     "minuman": "Mocha",
     "avatar": {"kulit": "#dfeaf5", "rambut": "#c9d8ee",
                "aksesori": "hantu"},
     "dialog": "Dulu aku suka sekali cokelat... Bisakah kopi hangat dengan "
               "susu dan rasa cokelat? Aku ingin mengenangnya lagi."},
    {"nama": "Zed", "ras": "Alien", "karakter": "Tergesa-gesa",
     "minuman": "Es Kopi Susu",
     "avatar": {"kulit": "#8fd694", "rambut": "#8fd694",
                "aksesori": "antena"},
     "dialog": "Planetku panasnya 400 derajat! Aku butuh kopi dingin pakai "
               "es, susu, dan manis gula aren khas bumi!"},
    {"nama": "Sora", "ras": "Kitsune", "karakter": "Ramah",
     "minuman": "Cappuccino",
     "avatar": {"kulit": "#f6dcc0", "rambut": "#e8873a",
                "aksesori": "telinga_hewan"},
     "dialog": "Kata nenekku, kopi sempurna itu sepertiga kopi, sepertiga "
               "susu, dan sepertiga busa. Bisa buatkan?"},
    {"nama": "Orin", "ras": "Kurcaci", "karakter": "Kritikus",
     "minuman": "Flat White",
     "avatar": {"kulit": "#e8b896", "rambut": "#c46a2b",
                "aksesori": "topi_jenggot"},
     "dialog": "Aku benci busa tebal. Buatkan kopi kuat, dua shot, dengan "
               "susu yang halus saja."},
    {"nama": "Lyra", "ras": "Putri Duyung", "karakter": "Ramah",
     "minuman": "Vanilla Latte",
     "avatar": {"kulit": "#f5d5c4", "rambut": "#2fb5b8",
                "aksesori": "sirip"},
     "dialog": "Aku ingin yang seperti latte, tapi manis dengan aroma "
               "bunga vanila."},
    {"nama": "Gorm", "ras": "Troll", "karakter": "Tergesa-gesa",
     "minuman": "Macchiato",
     "avatar": {"kulit": "#8aa86b", "rambut": "#4a5a35",
                "aksesori": "tanduk"},
     "dialog": "Kopi kecil saja! Cukup diberi sedikit 'noda' busa susu di "
               "atasnya."},
    {"nama": "Kael", "ras": "Elf Pemanah", "karakter": "Kritikus",
     "minuman": "Americano",
     "avatar": {"kulit": "#f0d2b4", "rambut": "#e6d27a",
                "aksesori": "telinga_lancip"},
     "dialog": "Tanganku masih gemetar setelah latihan memanah. Aku ingin "
               "kopi hitam yang ringan dan panjang. Airnya dulu, baru "
               "kopinya, supaya lapisan emasnya selamat."},
    {"nama": "Draka", "ras": "Naga Kecil", "karakter": "Ramah",
     "minuman": "Es Kopi Susu",
     "avatar": {"kulit": "#7fc7a1", "rambut": "#2f8f6f",
                "aksesori": "tanduk"},
     "dialog": "Napasku terlalu panas hari ini, uap keluar terus! Tolong "
               "buatkan yang dingin, ada susunya, manis aren."},
    {"nama": "Pip", "ras": "Goblin", "karakter": "Tergesa-gesa",
     "minuman": "Cappuccino",
     "avatar": {"kulit": "#9bcf6f", "rambut": "#3f6b2a",
                "aksesori": "telinga_lancip"},
     "dialog": "Aku baru menang tawar-menawar di pasar! Mau kopi hangat "
               "dengan busa susu yang tebal dan banyak. Cepat, cepat!"},
    {"nama": "Nova", "ras": "Robot", "karakter": "Kritikus",
     "minuman": "Flat White",
     "avatar": {"kulit": "#aab6c2", "rambut": "#5f6b78",
                "aksesori": "antena"},
     "dialog": "Kalkulasi selesai. Permintaan: kopi dua shot, susu halus, "
               "busa minimal. Toleransi error: nol."},
    {"nama": "Luna", "ras": "Penyihir", "karakter": "Ramah",
     "minuman": "Vanilla Latte",
     "avatar": {"kulit": "#f3d7c6", "rambut": "#3a2a5e",
                "aksesori": "topi_penyihir"},
     "dialog": "Ramuan terakhirku gagal total... Aku ingin kopi susu "
               "lembut yang harum dan manis oleh vanila untuk menenangkan "
               "diri."},
    {"nama": "Rudo", "ras": "Raksasa", "karakter": "Ramah",
     "minuman": "Mocha",
     "avatar": {"kulit": "#d9a47f", "rambut": "#5a3a22",
                "aksesori": "jenggot"},
     "dialog": "Aku sudah menginjak banyak desa hari ini, hehe. Mau "
               "minuman hangat yang manis cokelat, kopinya sedikit saja."},
]

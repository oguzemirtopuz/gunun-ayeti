"""Bilgisayar açılışında günün ayetini Gece Yeşili tasarımıyla gösterir."""
import random
import sys
import tkinter as tk
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ortak import (
    ayar_kaydet,
    ayar_yukle,
    bugunun_indeksi,
    dilim_al,
    favori_degistir,
    favori_mi,
    favorileri_yukle,
    kayitlari_yukle,
    kaynak_basligi,
)

PALETLER = {
    "gece": {
        "bg": "#13211c",
        "bg_alt": "#1c3029",
        "border": "#264037",
        "fg": "#f2efe6",
        "sub": "#8fa39b",
        "accent": "#8fbfa8",
        "accent_fg": "#10201a",
        "fav": "#d9b35f",
        "fav_fg": "#13211c",
    },
    "kagit": {
        "bg": "#f6f2e9",
        "bg_alt": "#ebe4d6",
        "border": "#d8cebc",
        "fg": "#232925",
        "sub": "#657068",
        "accent": "#2d5d4b",
        "accent_fg": "#ffffff",
        "fav": "#b8872f",
        "fav_fg": "#ffffff",
    },
}

kayitlar = kayitlari_yukle()
yedek_mi = len(kayitlar) == 1 and kayitlar[0]["kaynak"] == "Yedek"
bugun_idx = bugunun_indeksi(len(kayitlar))
aktif_idx = bugun_idx
ayar = ayar_yukle()
renk = PALETLER[ayar["tema"]]

pencere = tk.Tk()
pencere.title("Günün Ayeti")
pencere.configure(bg=renk["bg"], padx=26, pady=20)
pencere.geometry("650x440")
pencere.minsize(520, 340)
pencere.attributes("-topmost", True)


def buton_stili(btn, bg, fg, kalin=False):
    btn.configure(
        bg=bg,
        fg=fg,
        activebackground=bg,
        activeforeground=fg,
        relief="flat",
        bd=0,
        highlightthickness=1,
        highlightbackground=renk["border"],
        font=("Segoe UI", 9, "bold" if kalin else "normal"),
        cursor="hand2",
    )


def favoriler_penceresi():
    """Kayıtlı favori ayetleri listeleyen pencere."""
    win = tk.Toplevel(pencere)
    win.title("Favori Ayetlerim")
    win.configure(bg=renk["bg"], padx=20, pady=16)
    win.geometry("560x440")
    win.attributes("-topmost", True)

    baslik = tk.Label(win, text="Favori Ayetlerim", font=("Segoe UI", 12, "bold"), fg=renk["fav"], bg=renk["bg"])
    baslik.pack(anchor="w", pady=(0, 10))

    cerceve = tk.Frame(win, bg=renk["bg"])
    cerceve.pack(fill="both", expand=True)

    canvas = tk.Canvas(cerceve, bg=renk["bg"], highlightthickness=0)
    scroll = tk.Scrollbar(cerceve, orient="vertical", command=canvas.yview)
    liste_frame = tk.Frame(canvas, bg=renk["bg"])

    liste_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=liste_frame, anchor="nw", width=495)
    canvas.configure(yscrollcommand=scroll.set)
    canvas.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    def ciz_favlar():
        for w in liste_frame.winfo_children():
            w.destroy()
        favlar = favorileri_yukle()
        baslik.config(text=f"Favori Ayetlerim ({len(favlar)})")
        if not favlar:
            tk.Label(
                liste_frame,
                text="Henüz favorilere eklenmiş bir ayet yok.",
                font=("Segoe UI", 11),
                fg=renk["sub"],
                bg=renk["bg"],
                pady=20,
            ).pack(anchor="w")
            return

        for item in favlar:
            kart = tk.Frame(liste_frame, bg=renk["bg_alt"], padx=14, pady=10, highlightthickness=1, highlightbackground=renk["border"])
            kart.pack(fill="x", pady=5)
            tk.Label(kart, text=item["kaynak"], font=("Segoe UI", 10, "bold"), fg=renk["fav"], bg=renk["bg_alt"]).pack(anchor="w")
            tk.Label(kart, text=item["meal"], font=("Georgia", 11), fg=renk["fg"], bg=renk["bg_alt"], wraplength=455, justify="left").pack(anchor="w", pady=(4, 6))

            alt = tk.Frame(kart, bg=renk["bg_alt"])
            alt.pack(fill="x")

            def kopyala(kayit=item):
                win.clipboard_clear()
                win.clipboard_append(f"{kayit['kaynak']}\n{kayit['meal']}")

            def cikar(kayit=item):
                favori_degistir(kayit)
                ciz_favlar()
                guncelle()

            b_kop = tk.Button(alt, text="Kopyala", command=kopyala, padx=10, pady=3)
            buton_stili(b_kop, renk["bg"], renk["fg"])
            b_kop.pack(side="left")

            b_sil = tk.Button(alt, text="Çıkar", command=cikar, padx=10, pady=3)
            buton_stili(b_sil, renk["bg"], renk["sub"])
            b_sil.pack(side="right")

    ciz_favlar()


# --- Alt buton çubuğu (önce yerleştirilir ki hiçbir boyutta kesilmesin) ---
buton_bar = tk.Frame(pencere, bg=renk["bg"])
buton_bar.pack(side="bottom", fill="x", pady=(12, 0))

fav_btn = tk.Button(buton_bar, text="☆ Favorilere Ekle", command=lambda: fav_tikla(), padx=12, pady=6)
fav_btn.pack(side="left")

fav_liste_btn = tk.Button(buton_bar, text="Favoriler (0)", command=favoriler_penceresi, padx=12, pady=6)
fav_liste_btn.pack(side="left", padx=(8, 0))

kapat_btn = tk.Button(buton_bar, text="Kapat", command=pencere.destroy, padx=18, pady=6)
kapat_btn.pack(side="right")

# --- Ek okuma gezinti çubuğu ---
nav_bar = tk.Frame(pencere, bg=renk["bg"])
nav_bar.pack(side="bottom", fill="x", pady=(10, 0))

prev_btn = tk.Button(nav_bar, text="← Önceki", command=lambda: git(-ayar["ayet_sayisi"]), padx=10, pady=4)
prev_btn.pack(side="left")

next_btn = tk.Button(nav_bar, text="Sonraki →", command=lambda: git(ayar["ayet_sayisi"]), padx=10, pady=4)
next_btn.pack(side="left", padx=(6, 0))

rand_btn = tk.Button(nav_bar, text="Rastgele", command=lambda: rastgele(), padx=10, pady=4)
rand_btn.pack(side="left", padx=(6, 0))

home_btn = tk.Button(nav_bar, text="Bugüne dön", command=lambda: bugune_don(), padx=10, pady=4)
home_btn.pack(side="left", padx=(6, 0))

copy_btn = tk.Button(nav_bar, text="Kopyala", command=lambda: kopyala_aktif(), padx=10, pady=4)
copy_btn.pack(side="right")

# --- Üst başlık ve kontroller ---
ust_bar = tk.Frame(pencere, bg=renk["bg"])
ust_bar.pack(fill="x", pady=(0, 6))

baslik_lbl = tk.Label(ust_bar, text="", font=("Segoe UI", 13, "bold"), fg=renk["accent"], bg=renk["bg"])
baslik_lbl.pack(side="left")

sag_ust = tk.Frame(ust_bar, bg=renk["bg"])
sag_ust.pack(side="right")

adet_butonlari = {}
for sayi in (1, 3, 5):
    b = tk.Button(sag_ust, text=f"{sayi}", command=lambda s=sayi: adet_sec(s), padx=8, pady=2)
    b.pack(side="left", padx=(0, 4))
    adet_butonlari[sayi] = b

tema_btn = tk.Button(sag_ust, text="Kâğıt", command=lambda: tema_degistir(), padx=8, pady=2)
tema_btn.pack(side="left", padx=(4, 0))

alt_baslik_lbl = tk.Label(pencere, text="", font=("Segoe UI", 9), fg=renk["sub"], bg=renk["bg"])
alt_baslik_lbl.pack(anchor="w", pady=(0, 6))

ilerleme_canvas = tk.Canvas(pencere, height=4, bg=renk["bg_alt"], highlightthickness=0)
ilerleme_canvas.pack(fill="x", pady=(0, 12))

# --- Kaydırılabilir meal alanı ---
metin_cerceve = tk.Frame(pencere, bg=renk["bg"])
metin_cerceve.pack(fill="both", expand=True)

scroll = tk.Scrollbar(metin_cerceve)
metin_alani = tk.Text(
    metin_cerceve,
    wrap="word",
    height=6,
    bg=renk["bg"],
    fg=renk["fg"],
    font=("Georgia", 14),
    relief="flat",
    highlightthickness=0,
    borderwidth=0,
    padx=2,
    pady=4,
    spacing2=6,
    spacing3=10,
    yscrollcommand=scroll.set,
)
scroll.config(command=metin_alani.yview)
metin_alani.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")


def aktif_dilim():
    return dilim_al(kayitlar, aktif_idx, ayar["ayet_sayisi"])


def guncelle():
    global renk
    renk = PALETLER[ayar["tema"]]
    pencere.configure(bg=renk["bg"])
    for f in (ust_bar, sag_ust, nav_bar, buton_bar, metin_cerceve):
        f.configure(bg=renk["bg"])

    dilim = aktif_dilim()
    baslik = kaynak_basligi(dilim)
    toplam = len(kayitlar)
    sira = (aktif_idx % toplam) + 1 if toplam else 1

    baslik_lbl.config(text=baslik, fg=renk["accent"], bg=renk["bg"])
    alt_metin = (
        f"Bugünün kaydı · Mushaf sırası · {sira} / {toplam}"
        if aktif_idx == bugun_idx
        else f"Ek okuma · Bugünün sırasını değiştirmez · {sira} / {toplam}"
    )
    alt_baslik_lbl.config(text=alt_metin, fg=renk["sub"], bg=renk["bg"])

    ilerleme_canvas.configure(bg=renk["bg_alt"])
    ilerleme_canvas.delete("all")
    genislik = max(ilerleme_canvas.winfo_width(), 560)
    doluluk = max(4, int(genislik * (sira / max(toplam, 1))))
    ilerleme_canvas.create_rectangle(0, 0, doluluk, 4, fill=renk["accent"], width=0)

    metin_alani.configure(state="normal", bg=renk["bg"], fg=renk["fg"])
    metin_alani.delete("1.0", "end")
    metin_alani.tag_configure("ref", foreground=renk["accent"], font=("Segoe UI", 9, "bold"))
    metin_alani.tag_configure("tefsir", foreground=renk["sub"], font=("Segoe UI", 10))
    for i, item in enumerate(dilim):
        if len(dilim) > 1:
            metin_alani.insert("end", f"{item['kaynak'].split(' ')[-1]}  ", "ref")
        metin_alani.insert("end", item["meal"])
        if item.get("tefsir"):
            metin_alani.insert("end", f"\n{item['tefsir']}", "tefsir")
        if i < len(dilim) - 1:
            metin_alani.insert("end", "\n\n")
    metin_alani.configure(state="disabled")

    for btn in (prev_btn, next_btn, rand_btn, home_btn, copy_btn, fav_liste_btn):
        buton_stili(btn, renk["bg_alt"], renk["fg"])
    buton_stili(kapat_btn, renk["accent"], renk["accent_fg"], kalin=True)

    for s, b in adet_butonlari.items():
        if s == ayar["ayet_sayisi"]:
            buton_stili(b, renk["accent"], renk["accent_fg"], kalin=True)
        else:
            buton_stili(b, renk["bg_alt"], renk["sub"])

    tema_btn.config(text="Kâğıt" if ayar["tema"] == "gece" else "Gece")
    buton_stili(tema_btn, renk["bg_alt"], renk["fg"])

    favlar = favorileri_yukle()
    fav_liste_btn.config(text=f"Favoriler ({len(favlar)})")
    if yedek_mi:
        fav_btn.config(state="disabled", text="☆ Favorilere Ekle")
        buton_stili(fav_btn, renk["bg_alt"], renk["sub"])
    elif favori_mi(baslik):
        fav_btn.config(state="normal", text="★ Favorilerden Çıkar")
        buton_stili(fav_btn, renk["fav"], renk["fav_fg"], kalin=True)
    else:
        fav_btn.config(state="normal", text="☆ Favorilere Ekle")
        buton_stili(fav_btn, renk["bg_alt"], renk["fg"])

    if aktif_idx == bugun_idx:
        home_btn.pack_forget()
    else:
        home_btn.pack(side="left", padx=(6, 0))


def git(delta):
    global aktif_idx
    aktif_idx = (aktif_idx + delta) % len(kayitlar)
    guncelle()


def rastgele():
    global aktif_idx
    if len(kayitlar) > 1:
        aktif_idx = random.randrange(len(kayitlar))
    guncelle()


def bugune_don():
    global aktif_idx
    aktif_idx = bugun_idx
    guncelle()


def adet_sec(sayi):
    ayar["ayet_sayisi"] = sayi
    ayar_kaydet(ayar)
    guncelle()


def tema_degistir():
    ayar["tema"] = "kagit" if ayar["tema"] == "gece" else "gece"
    ayar_kaydet(ayar)
    guncelle()


def kopyala_aktif():
    dilim = aktif_dilim()
    metin = kaynak_basligi(dilim) + "\n" + "\n".join(f"{x['kaynak'].split(' ')[-1]} {x['meal']}" for x in dilim)
    pencere.clipboard_clear()
    pencere.clipboard_append(metin)
    copy_btn.config(text="Kopyalandı")
    pencere.after(1200, lambda: copy_btn.config(text="Kopyala"))


def fav_tikla():
    if yedek_mi:
        return
    dilim = aktif_dilim()
    baslik = kaynak_basligi(dilim)
    meal = dilim[0]["meal"] if len(dilim) == 1 else " ".join(f"{x['kaynak'].split(' ')[-1]} {x['meal']}" for x in dilim)
    favori_degistir({"kaynak": baslik, "meal": meal, "tefsir": ""})
    guncelle()


guncelle()
pencere.bind("<Escape>", lambda e: pencere.destroy())
pencere.bind("<Left>", lambda e: git(-ayar["ayet_sayisi"]))
pencere.bind("<Right>", lambda e: git(ayar["ayet_sayisi"]))
pencere.mainloop()

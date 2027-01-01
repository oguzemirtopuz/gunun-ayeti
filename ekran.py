"""Bilgisayar açılışında günün ayetini gösterir ve favori yönetimini sağlar."""
import sys
import tkinter as tk
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from ortak import bugunun_kaydi, favori_degistir, favori_mi, favorileri_yukle

BG = "#14201c"
BG_ALT = "#1c2c26"
FG = "#f2efe6"
FG_SUB = "#b9c4be"
ACCENT = "#8fbfa8"
FAV_ACTIVE = "#e6b85c"


def favoriler_penceresi(ust):
    """Kayıtlı favori ayetleri listeleyen yardımcı pencere."""
    win = tk.Toplevel(ust)
    win.title("Favori Ayetlerim")
    win.configure(bg=BG, padx=20, pady=16)
    win.geometry("560x440")
    win.attributes("-topmost", True)

    ust_bar = tk.Frame(win, bg=BG)
    ust_bar.pack(fill="x", pady=(0, 10))
    baslik = tk.Label(
        ust_bar,
        text="Favori Ayetlerim",
        font=("Segoe UI", 12, "bold"),
        fg=ACCENT,
        bg=BG,
    )
    baslik.pack(side="left")

    icerik = tk.Frame(win, bg=BG)
    icerik.pack(fill="both", expand=True)

    canvas = tk.Canvas(icerik, bg=BG, highlightthickness=0)
    scroll = tk.Scrollbar(icerik, orient="vertical", command=canvas.yview)
    liste_frame = tk.Frame(canvas, bg=BG)

    liste_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all")),
    )
    canvas.create_window((0, 0), window=liste_frame, anchor="nw", width=495)
    canvas.configure(yscrollcommand=scroll.set)

    canvas.pack(side="left", fill="both", expand=True)
    scroll.pack(side="right", fill="y")

    def ciz():
        for w in liste_frame.winfo_children():
            w.destroy()

        favlar = favorileri_yukle()
        baslik.config(text=f"Favori Ayetlerim ({len(favlar)})")

        if not favlar:
            tk.Label(
                liste_frame,
                text="Henüz favorilere eklenmiş bir ayet yok.",
                font=("Segoe UI", 11),
                fg=FG_SUB,
                bg=BG,
                pady=24,
            ).pack(anchor="w")
            return

        for item in favlar:
            kart = tk.Frame(liste_frame, bg=BG_ALT, padx=14, pady=10)
            kart.pack(fill="x", pady=5)

            tk.Label(
                kart,
                text=item["kaynak"],
                font=("Segoe UI", 10, "bold"),
                fg=FAV_ACTIVE,
                bg=BG_ALT,
            ).pack(anchor="w")

            tk.Label(
                kart,
                text=item["meal"],
                font=("Segoe UI", 11),
                fg=FG,
                bg=BG_ALT,
                wraplength=455,
                justify="left",
            ).pack(anchor="w", pady=(4, 6))

            if item.get("tefsir"):
                tk.Label(
                    kart,
                    text=item["tefsir"],
                    font=("Segoe UI", 9),
                    fg=FG_SUB,
                    bg=BG_ALT,
                    wraplength=455,
                    justify="left",
                ).pack(anchor="w", pady=(0, 6))

            alt = tk.Frame(kart, bg=BG_ALT)
            alt.pack(fill="x")

            def cikar(kayit=item):
                favori_degistir(kayit)
                ciz()
                guncelle_butonlar()

            def kopyala(kayit=item):
                metin = f"{kayit['kaynak']}\n{kayit['meal']}"
                if kayit.get("tefsir"):
                    metin += f"\n\n{kayit['tefsir']}"
                win.clipboard_clear()
                win.clipboard_append(metin)

            tk.Button(alt, text="Kopyala", command=kopyala, padx=8).pack(side="left")
            tk.Button(alt, text="Çıkar", command=cikar, padx=8).pack(side="right")

    ciz()


k = bugunun_kaydi()
yedek_mi = k["kaynak"] == "Yedek"

pencere = tk.Tk()
pencere.title("Günün Ayeti")
pencere.configure(bg=BG, padx=28, pady=22)
pencere.geometry("600x360")
pencere.minsize(460, 260)
pencere.attributes("-topmost", True)

tk.Label(
    pencere,
    text=k["kaynak"],
    font=("Segoe UI", 12, "bold"),
    fg=ACCENT,
    bg=BG,
).pack(anchor="w", pady=(0, 8))

# Uzun ayetlerde taşmayı önlemek için kaydırılabilir ve tam metni gösteren alan
metin_cerceve = tk.Frame(pencere, bg=BG)
metin_cerceve.pack(fill="both", expand=True)

scroll = tk.Scrollbar(metin_cerceve)
metin_alani = tk.Text(
    metin_cerceve,
    wrap="word",
    bg=BG,
    fg=FG,
    font=("Segoe UI", 14),
    relief="flat",
    highlightthickness=0,
    borderwidth=0,
    padx=2,
    pady=4,
    yscrollcommand=scroll.set,
)
scroll.config(command=metin_alani.yview)

metin_alani.insert("end", k["meal"])
if k.get("tefsir"):
    metin_alani.tag_configure("tefsir", foreground=FG_SUB, font=("Segoe UI", 11))
    metin_alani.insert("end", f"\n\n{k['tefsir']}", "tefsir")
metin_alani.config(state="disabled")

metin_alani.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")

buton_bar = tk.Frame(pencere, bg=BG)
buton_bar.pack(fill="x", pady=(14, 0))


def guncelle_butonlar():
    sayi = len(favorileri_yukle())
    fav_liste_btn.config(text=f"Favoriler ({sayi})")
    if yedek_mi:
        fav_btn.config(state="disabled", text="Favorilere Ekle")
    elif favori_mi(k["kaynak"]):
        fav_btn.config(text="★ Favorilerden Çıkar", bg=FAV_ACTIVE, fg="#14201c")
    else:
        fav_btn.config(text="☆ Favorilere Ekle", bg=BG_ALT, fg=FG)


def fav_tikla():
    if yedek_mi:
        return
    favori_degistir(k)
    guncelle_butonlar()


fav_btn = tk.Button(buton_bar, text="☆ Favorilere Ekle", command=fav_tikla, padx=12, pady=4)
fav_btn.pack(side="left")

fav_liste_btn = tk.Button(
    buton_bar,
    text="Favoriler (0)",
    command=lambda: favoriler_penceresi(pencere),
    padx=12,
    pady=4,
)
fav_liste_btn.pack(side="left", padx=(8, 0))

tk.Button(buton_bar, text="Okudum", command=pencere.destroy, padx=16, pady=4).pack(side="right")

guncelle_butonlar()
pencere.bind("<Escape>", lambda e: pencere.destroy())
pencere.mainloop()

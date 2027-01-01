import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

TR = timezone(timedelta(hours=3))
BASLANGIC_TARIHI = date(2027, 1, 1)  # Bu tarihte Fâtiha 1:1 gösterilir
VERI = Path(__file__).with_name("veri.json")
FAVORILER = Path(__file__).with_name("favoriler.json")
AYARLAR = Path(__file__).with_name("ayarlar.json")
YEDEK = {
    "kaynak": "Yedek",
    "meal": "Bugünün kaydı okunamadı. veri_hazirla.py dosyasını çalıştır.",
    "tefsir": "",
}


def kayitlari_yukle():
    """Tüm ayet kayıtlarını veri.json dosyasından okur; hata durumunda yedek döner."""
    try:
        veri = json.loads(VERI.read_text(encoding="utf-8"))
        return veri if isinstance(veri, list) and veri else [YEDEK]
    except (OSError, ValueError):
        return [YEDEK]


def bugunun_indeksi(toplam):
    """BASLANGIC_TARIHI gününden bu yana geçen güne göre Mushaf indeksini döner."""
    if toplam <= 0:
        return 0
    fark = (datetime.now(TR).date() - BASLANGIC_TARIHI).days
    return fark % toplam


def dilim_al(kayitlar, bas_idx, adet=1):
    """Verilen indeksten itibaren adet kadar ardışık ayeti wrap-around ile döner."""
    if not kayitlar:
        return [YEDEK]
    n = len(kayitlar)
    return [kayitlar[(bas_idx + i) % n] for i in range(max(1, adet))]


def kaynak_basligi(dilim):
    """Tek veya çoklu ayet dilimi için okunaklı kaynak başlığı üretir."""
    if len(dilim) == 1:
        return dilim[0]["kaynak"]
    ilk = dilim[0]["kaynak"]
    son = dilim[-1]["kaynak"]
    ilk_sure = " ".join(ilk.split(" ")[:-1])
    son_sure = " ".join(son.split(" ")[:-1])
    son_ayet_no = son.split(":")[-1]
    return f"{ilk}–{son_ayet_no}" if ilk_sure == son_sure else f"{ilk} – {son}"


def bugunun_kaydi():
    """Telefon ve bilgisayar aynı tarihte Mushaf sırasıyla aynı ayeti seçer.

    BASLANGIC_TARIHI günü Fâtiha 1:1'den başlar, her gün bir sonraki ayete geçer.
    Tüm Kur'an veri.json içinde olduğu için hiçbir ayet tekrar etmez,
    hepsi bitince mod (%) işlemiyle otomatik olarak en başa döner.
    """
    kayitlar = kayitlari_yukle()
    return kayitlar[bugunun_indeksi(len(kayitlar))]


def ayar_yukle():
    """Yerel kullanıcı ayarlarını okur (varsayılan: 1 ayet, gece yeşili tema)."""
    varsayilan = {"ayet_sayisi": 1, "tema": "gece"}
    try:
        veri = json.loads(AYARLAR.read_text(encoding="utf-8"))
        if isinstance(veri, dict):
            adet = veri.get("ayet_sayisi", 1)
            tema = veri.get("tema", "gece")
            return {
                "ayet_sayisi": adet if adet in (1, 3, 5) else 1,
                "tema": tema if tema in ("gece", "kagit") else "gece",
            }
    except (OSError, ValueError):
        pass
    return varsayilan


def ayar_kaydet(ayar):
    """Yerel kullanıcı ayarlarını ayarlar.json dosyasına yazar."""
    AYARLAR.write_text(
        json.dumps(ayar, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def favorileri_yukle():
    """Kayıtlı favori ayetleri favoriler.json dosyasından okur."""
    try:
        veri = json.loads(FAVORILER.read_text(encoding="utf-8"))
        return veri if isinstance(veri, list) else []
    except (OSError, ValueError):
        return []


def favorileri_kaydet(liste):
    """Favori listesini favoriler.json dosyasına UTF-8 olarak yazar."""
    FAVORILER.write_text(
        json.dumps(liste, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def favori_mi(kaynak):
    """Verilen kaynak (ör. 'Fâtiha 1:1' veya 'Fâtiha 1:1–3') favorilerde var mı kontrol eder."""
    return any(item.get("kaynak") == kaynak for item in favorileri_yukle())


def favori_degistir(kayit):
    """Ayet favoride yoksa ekler (True), varsa çıkarır (False)."""
    liste = favorileri_yukle()
    kaynak = kayit.get("kaynak")
    for i, item in enumerate(liste):
        if item.get("kaynak") == kaynak:
            liste.pop(i)
            favorileri_kaydet(liste)
            return False

    liste.append({
        "kaynak": kayit["kaynak"],
        "meal": kayit["meal"],
        "tefsir": kayit.get("tefsir", ""),
        "eklenme_tarihi": datetime.now(TR).strftime("%Y-%m-%d"),
    })
    favorileri_kaydet(liste)
    return True

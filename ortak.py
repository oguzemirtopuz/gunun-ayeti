import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

TR = timezone(timedelta(hours=3))
BASLANGIC_TARIHI = date(2027, 1, 1)  # Bu tarihte Fâtiha 1:1 gösterilir
VERI = Path(__file__).with_name("veri.json")
FAVORILER = Path(__file__).with_name("favoriler.json")
YEDEK = {
    "kaynak": "Yedek",
    "meal": "Bugünün kaydı okunamadı. veri_hazirla.py dosyasını çalıştır.",
    "tefsir": "",
}


def bugunun_kaydi():
    """Telefon ve bilgisayar aynı tarihte Mushaf sırasıyla aynı ayeti seçer.

    BASLANGIC_TARIHI günü Fâtiha 1:1'den başlar, her gün bir sonraki ayete geçer.
    Tüm Kur'an veri.json içinde olduğu için hiçbir ayet tekrar etmez,
    hepsi bitince mod (%) işlemiyle otomatik olarak en başa döner.
    """
    try:
        kayitlar = json.loads(VERI.read_text(encoding="utf-8"))
        fark = (datetime.now(TR).date() - BASLANGIC_TARIHI).days
        return kayitlar[fark % len(kayitlar)]
    except (OSError, ValueError, ZeroDivisionError):
        return YEDEK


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
    """Verilen kaynak (ör. 'Bakara 2:152') favorilerde var mı kontrol eder."""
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

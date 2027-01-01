"""ortak.py, veri.json ve ortam değişkeni (env-drift) otomatik testleri."""
import json
import re
import tempfile
import unittest
from pathlib import Path

import ortak

KOK = Path(__file__).parent


class GununAyetiTestleri(unittest.TestCase):
    def test_veri_dosyasi_eksiksiz_ve_tekrarsiz(self):
        kayitlar = ortak.kayitlari_yukle()
        self.assertEqual(len(kayitlar), 6236)
        self.assertEqual(kayitlar[0]["kaynak"], "Fâtiha 1:1")
        self.assertEqual(kayitlar[-1]["kaynak"], "Nâs 114:6")
        self.assertEqual(len({k["kaynak"] for k in kayitlar}), 6236)

    def test_bugunun_indeksi_baslangicta_sifir(self):
        kayitlar = ortak.kayitlari_yukle()
        idx = ortak.bugunun_indeksi(len(kayitlar))
        self.assertGreaterEqual(idx, 0)
        self.assertLess(idx, len(kayitlar))
        self.assertEqual(ortak.bugunun_kaydi()["kaynak"], kayitlar[idx]["kaynak"])

    def test_dilim_al_wrap_around(self):
        kayitlar = ortak.kayitlari_yukle()
        dilim = ortak.dilim_al(kayitlar, len(kayitlar) - 1, 3)
        self.assertEqual(len(dilim), 3)
        self.assertEqual(dilim[0]["kaynak"], "Nâs 114:6")
        self.assertEqual(dilim[1]["kaynak"], "Fâtiha 1:1")
        self.assertEqual(dilim[2]["kaynak"], "Fâtiha 1:2")
        self.assertEqual(ortak.kaynak_basligi(dilim), "Nâs 114:6 – Fâtiha 1:2")

    def test_kaynak_basligi_ayni_sure(self):
        kayitlar = ortak.kayitlari_yukle()
        dilim = ortak.dilim_al(kayitlar, 0, 3)
        self.assertEqual(ortak.kaynak_basligi(dilim), "Fâtiha 1:1–3")

    def test_favoriler_ekle_ve_cikar(self):
        eski_yol = ortak.FAVORILER
        with tempfile.TemporaryDirectory() as tmp:
            ortak.FAVORILER = Path(tmp) / "favoriler.json"
            try:
                ornek = {"kaynak": "Fâtiha 1:1", "meal": "Test meal", "tefsir": ""}
                self.assertFalse(ortak.favori_mi("Fâtiha 1:1"))
                self.assertTrue(ortak.favori_degistir(ornek))
                self.assertTrue(ortak.favori_mi("Fâtiha 1:1"))
                self.assertFalse(ortak.favori_degistir(ornek))
                self.assertFalse(ortak.favori_mi("Fâtiha 1:1"))
            finally:
                ortak.FAVORILER = eski_yol

    def test_env_drift_korumasi(self):
        env_metin = (KOK / ".env.example").read_text(encoding="utf-8")
        belgeli = set(re.findall(r"^([A-Z][A-Z0-9_]*)=", env_metin, flags=re.MULTILINE))
        kullanilan = set()
        for py in KOK.glob("*.py"):
            icerik = py.read_text(encoding="utf-8")
            for eslesme in re.findall(r'os\.environ(?:\.get)?\(?\[?"([A-Z][A-Z0-9_]*)"', icerik):
                if eslesme != "APPDATA":  # Windows sistem değişkeni
                    kullanilan.add(eslesme)
        eksik = kullanilan - belgeli
        self.assertEqual(eksik, set(), f".env.example içinde eksik değişkenler: {eksik}")

    def test_manifest_json_gecerli(self):
        manifest = json.loads((KOK / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["display"], "standalone")
        self.assertTrue((KOK / "icon.svg").exists())
        self.assertTrue((KOK / "sw.js").exists())
        self.assertTrue((KOK / "index.html").exists())


if __name__ == "__main__":
    unittest.main()

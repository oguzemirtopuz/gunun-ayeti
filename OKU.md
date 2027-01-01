# Kurulum

## Nasıl Çalışır?
- `veri.json` içinde Kur'an'daki tüm ayetler (6.236 ayet) **Mushaf sırasıyla** bulunur.
- Her gün sıradaki ayet gösterilir; hiçbir ayet 2. kez gelmez. Tüm ayetler bitince otomatik olarak en başa döner.
- Telefon ve bilgisayar aynı gün aynı ayeti gösterir.
- Beğendiğin ayetleri bilgisayar penceresinden **Favorilere Ekle** butonuyla `favoriler.json` içine kaydedebilirsin.

## Bilgisayar
1. Python kur (python.org), kurulumda "Add to PATH" işaretli olsun.
2. Bu klasörde: `python veri_hazirla.py`
3. Dene: `python ekran.py`
4. Açılışa ekle: `python baslangica_ekle.py` (klasörü taşırsan tekrar çalıştır)

## Telefon
1. "ntfy" uygulamasını kur, tahmin edilmesi zor bir konu adına abone ol (ör. ayet-k7q2m9x4).
   Konu adını bilen herkes okuyabilir.
2. GitHub'da **private** bir repo aç, bu klasördeki her şeyi yükle (`veri.json` ve `.github` dahil).
3. Repo > Settings > Secrets and variables > Actions > New repository secret:
   ad `NTFY_KONU`, değer konu adın.
4. Actions > Günün ayeti > Run workflow ile dene. 07:00'den önce çalıştırırsan bildirim **her gün** 07:00'ye ertelenir.

## İçerik
- Meal kaynağı: Diyanet (`tr.diyanet`). Elmalılı için `veri_hazirla.py` içinde `MEAL = "tr.yazir"` yapıp tekrar çalıştır.
- Tefsir notu: `veri.json` içindeki `"tefsir"` alanına güvendiğin kaynaktan 2-3 cümle yazabilirsin.
- Değişiklikten sonra `veri.json`'u repoya tekrar yükle, yoksa telefonla bilgisayar farklı ayet gösterir.

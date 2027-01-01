# Kurulum

## Nasıl Çalışır?
- `veri.json` içinde Kur'an'daki tüm ayetler (6.236 ayet) **Mushaf sırasıyla** bulunur.
- Başlangıç tarihi `2027-01-01` (`Fâtiha 1:1`); her gün sıradaki ayet gösterilir, bitince otomatik en başa döner.
- Telefon bildirimi (`ntfy`), telefon web uygulaması (PWA) ve bilgisayar penceresi (`ekran.py`) **aynı ayeti** gösterir.
- Hem bilgisayarda hem PWA'da **Gece Yeşili / Kâğıt** tema, **1 / 3 / 5 ayet**, **Önceki / Sonraki / Rastgele / Bugüne dön**, **Kopyala** ve **Favorilerim** bulunur.

## Bilgisayar
1. Python kur (python.org), kurulumda "Add to PATH" işaretli olsun.
2. Dene: `python ekran.py`
3. Açılışa ekle: `python baslangica_ekle.py` (klasörü taşırsan tekrar çalıştır)

## Telefon Bildirimi (`ntfy`)
1. "ntfy" uygulamasını kur, tahmin edilmesi zor bir konu adına abone ol (uyku modunda anında teslimat açık, başka sunucu kapalı).
2. GitHub Repo > Settings > Secrets and variables > Actions > New repository secret:
   - `NTFY_KONU`: abone olduğun konu adı
   - `UYGULAMA_URL` (isteğe bağlı): Vercel'de yayınladığın PWA adresi (bildirime dokununca uygulama açılır)
3. Actions > Günün ayeti > Run workflow ile dene. Her gün 07:00'de bildirim düşer.

## Telefon Uygulaması (PWA — Vercel ile Ücretsiz)
1. [vercel.com](https://vercel.com) hesabında `oguzemirtopuz/gunun-ayeti` reposunu seçip **Deploy** et (ek ayar gerekmez).
2. Verilen `https://...vercel.app` adresini telefondan açıp **Ana Ekrana Ekle** seç.
3. Aynı adresi GitHub secret olarak `UYGULAMA_URL` adıyla eklersen sabah 07:00 bildirimine dokunduğunda doğrudan uygulama açılır.

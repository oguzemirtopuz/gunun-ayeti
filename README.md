# Günün Ayeti (Daily Quran Verse)

A lightweight, offline-capable daily Quran reading system synchronized across Windows desktop, mobile push notifications (`ntfy`), and an installable Progressive Web App (PWA) using a single Mushaf-ordered data source (`veri.json`, 6,236 verses).

**Live PWA:** [https://gunun-ayeti.vercel.app](https://gunun-ayeti.vercel.app)

## Features

- **Single source of truth:** All 6,236 verses (`tr.diyanet` Turkish translation via [AlQuran Cloud API](https://alquran.cloud/api)) stored in Mushaf order inside `veri.json`. No verse repeats until the entire Quran is completed, then it wraps back to `Fâtiha 1:1`.
- **Daily sync across devices:** Desktop (`ekran.py`), phone notification (`bildirim.py`), and PWA (`index.html`) derive today's index from `BASLANGIC_TARIHI` (`2027-01-01`, UTC+3).
- **Installable mobile PWA:** Dark forest green (*Gece Yeşili*) and parchment (*Kâğıt*) themes, `1 / 3 / 5` verses per day selector, extra reading navigation (*Previous / Next / Random / Today*), progress bar, copy action, local favorites (`localStorage`), and offline support via Service Worker (`sw.js`).
- **Desktop startup window (`ekran.py`):** Matching *Gece Yeşili* Tkinter UI with serif reading typography, scrollable verse area, keyboard navigation (`←` / `→` / `Esc`), extra reading controls, and local favorites (`favoriler.json`).
- **Daily 07:00 push notifications (`bildirim.py`):** Runs via GitHub Actions every day at 04:17 TR and schedules delivery for 07:00 TR via `ntfy` with optional `UYGULAMA_URL` click action to open the PWA directly. Includes an automatic monthly keepalive commit to avoid GitHub's 60-day schedule suspension.
- **Privacy & safety:** No secrets or personal data are stored in the repository; `NTFY_KONU` and `UYGULAMA_URL` live in GitHub Actions Secrets, and local favorites/settings (`favoriler.json`, `ayarlar.json`) are gitignored.

## Architecture

| File / Path | Responsibility |
| --- | --- |
| `ortak.py` | Shared date/index logic, multi-verse slicing, settings (`ayarlar.json`), and local favorites (`favoriler.json`). |
| `veri_hazirla.py` | Fetches the complete Quran translation in Mushaf order into `veri.json`. |
| `veri.json` | 6,236 verses in Mushaf order (source: `api.alquran.cloud`, `tr.diyanet`). |
| `ekran.py` | Windows desktop UI (Tkinter) launched on login via `baslangica_ekle.py`. |
| `bildirim.py` | Daily `ntfy` notification sender triggered by `.github/workflows/sabah.yml`. |
| `index.html`, `manifest.json`, `sw.js`, `icon.svg` | Zero-build installable PWA sharing the exact same `veri.json`. |
| `test_ortak.py` | Automated unit tests for verse indexing, wrap-around, favorites, manifest validity, and env-drift. |

## Setup

### Desktop (Windows)
```powershell
python veri_hazirla.py
python ekran.py
python baslangica_ekle.py
```

### Notifications (GitHub Actions + `ntfy`)
1. Subscribe to a hard-to-guess topic in the `ntfy` mobile app (with Instant Delivery enabled).
2. Add GitHub repository secret `NTFY_KONU` with that topic name.
3. Optionally deploy the repository root to Vercel and add `UYGULAMA_URL` as a GitHub secret so tapping the morning notification opens the PWA directly.

### Tests
```powershell
python -m unittest test_ortak.py -v
```

## Notes

- Translation data is fetched from `api.alquran.cloud` (`tr.diyanet`). Minor punctuation or wording differences may exist compared to newer official printings; for definitive reference, compare with [kuran.diyanet.gov.tr](https://kuran.diyanet.gov.tr).
- Favorites and daily verse count (`1 / 3 / 5`) are stored locally per device.

## License

MIT — Copyright (c) 2027 Oğuz Emir Topuz

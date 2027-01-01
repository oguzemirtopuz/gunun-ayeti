// Çevrimdışı kullanım için Service Worker önbelleği
const ONBELLEK_ADI = "gunun-ayeti-v1";
const DOSYALAR = [
  "./",
  "./index.html",
  "./manifest.json",
  "./icon.svg",
  "./veri.json",
];

self.addEventListener("install", (olay) => {
  olay.waitUntil(
    caches.open(ONBELLEK_ADI).then((cache) => cache.addAll(DOSYALAR))
  );
  self.skipWaiting();
});

self.addEventListener("activate", (olay) => {
  olay.waitUntil(
    caches.keys().then((anahtarlar) =>
      Promise.all(
        anahtarlar
          .filter((ad) => ad !== ONBELLEK_ADI)
          .map((ad) => caches.delete(ad))
      )
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (olay) => {
  if (olay.request.method !== "GET") return;
  olay.respondWith(
    caches.match(olay.request).then((kayitli) => {
      if (kayitli) return kayitli;
      return fetch(olay.request)
        .then((yanit) => {
          if (yanit && yanit.status === 200) {
            const kopya = yanit.clone();
            caches.open(ONBELLEK_ADI).then((cache) => cache.put(olay.request, kopya));
          }
          return yanit;
        })
        .catch(() => caches.match("./index.html"));
    })
  );
});

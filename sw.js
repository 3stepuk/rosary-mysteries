const CACHE = "rosary-202612061311";
const FILES = [
  "./",
  "./index.html",
  "./prayers.html",
  "./promises.html",
  "./history.html",
  "./assets/style.css",
  "./assets/app.js",
  "./assets/guide.js",
  "./assets/icon.svg",
  "./assets/fonts/cinzel-400.woff2",
  "./assets/fonts/cinzel-600.woff2",
  "./assets/fonts/lora-400.woff2",
  "./assets/fonts/lora-600.woff2",
  "./assets/fonts/lora-400-italic.woff2",
  "./manifest.webmanifest",
  "./mysteries/annunciation.html",
  "./images/mysteries/annunciation.jpg",
  "./mysteries/visitation.html",
  "./images/mysteries/visitation.jpg",
  "./mysteries/nativity.html",
  "./images/mysteries/nativity.jpg",
  "./mysteries/presentation.html",
  "./images/mysteries/presentation.jpg",
  "./mysteries/finding.html",
  "./images/mysteries/finding.jpg",
  "./mysteries/agony.html",
  "./images/mysteries/agony.jpg",
  "./mysteries/scourging.html",
  "./images/mysteries/scourging.jpg",
  "./mysteries/crowning.html",
  "./images/mysteries/crowning.jpg",
  "./mysteries/carrying.html",
  "./images/mysteries/carrying.jpg",
  "./mysteries/crucifixion.html",
  "./images/mysteries/crucifixion.jpg",
  "./mysteries/resurrection.html",
  "./images/mysteries/resurrection.jpg",
  "./mysteries/ascension.html",
  "./images/mysteries/ascension.jpg",
  "./mysteries/pentecost.html",
  "./images/mysteries/pentecost.jpg",
  "./mysteries/assumption.html",
  "./images/mysteries/assumption.jpg",
  "./mysteries/coronation.html",
  "./images/mysteries/coronation.jpg",
  "./mysteries/baptism.html",
  "./images/mysteries/baptism.jpg",
  "./mysteries/cana.html",
  "./images/mysteries/cana.jpg",
  "./mysteries/proclamation.html",
  "./images/mysteries/proclamation.jpg",
  "./mysteries/transfiguration.html",
  "./images/mysteries/transfiguration.jpg",
  "./mysteries/institution.html",
  "./images/mysteries/institution.jpg"
];
self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) =>
    Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))
  ).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  e.respondWith(
    caches.match(e.request).then((hit) => hit || fetch(e.request).then((resp) => {
      if (resp && resp.ok) { const copy = resp.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); }
      return resp;
    }).catch(() => caches.match("./index.html")))
  );
});

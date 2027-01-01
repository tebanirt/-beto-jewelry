// Phone alerts for the private workspace. No page is stored on the phone.
self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (event) => event.waitUntil(self.clients.claim()));

self.addEventListener("push", (event) => {
  let m = {};
  try {
    m = event.data ? event.data.json() : {};
  } catch {}
  const jobs = [
    self.registration.showNotification(m.title || "Beto Jewelry", {
      body: m.body || "",
      tag: m.tag || "beto",
      renotify: true,
      icon: "/bureau-icon-192.png",
      data: { url: m.url || "/admin/lauren" },
    }),
  ];
  if (typeof m.badge === "number" && self.navigator.setAppBadge) {
    jobs.push((m.badge > 0 ? self.navigator.setAppBadge(m.badge) : self.navigator.clearAppBadge()).catch(() => {}));
  }
  event.waitUntil(Promise.all(jobs));
});

self.addEventListener("notificationclick", (event) => {
  event.notification.close();
  const url = new URL((event.notification.data && event.notification.data.url) || "/admin/lauren", self.location.origin).href;
  event.waitUntil(
    self.clients.matchAll({ type: "window", includeUncontrolled: true }).then(async (windows) => {
      const open = windows.find((w) => new URL(w.url).pathname.startsWith("/admin"));
      if (!open) return self.clients.openWindow(url);
      await open.focus();
      return open.navigate ? open.navigate(url).catch(() => self.clients.openWindow(url)) : self.clients.openWindow(url);
    })
  );
});

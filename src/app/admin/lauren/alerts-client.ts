import { api } from "./ui";

const PATH = "/api/admin/workspace/push";

function toBytes(base64: string) {
  const raw = atob((base64 + "=".repeat((4 - (base64.length % 4)) % 4)).replace(/-/g, "+").replace(/_/g, "/"));
  return Uint8Array.from(raw, (c) => c.charCodeAt(0));
}

export type AlertState = "on" | "off" | "blocked" | "install" | "unsupported";

export const isIOS = () => /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
export const isInstalled = () => window.matchMedia("(display-mode: standalone)").matches || (navigator as Navigator & { standalone?: boolean }).standalone === true;

const worker = () => navigator.serviceWorker.register("/bureau-sw.js", { scope: "/admin/", updateViaCache: "none" });

export async function alertState(): Promise<AlertState> {
  if (!("serviceWorker" in navigator) || !("PushManager" in window) || !("Notification" in window)) {
    // On an iPhone, alerts exist only once the app is on the Home Screen.
    return isIOS() && !isInstalled() ? "install" : "unsupported";
  }
  if (Notification.permission === "denied") return "blocked";
  const sub = await (await worker()).pushManager.getSubscription();
  return sub && Notification.permission === "granted" ? "on" : "off";
}

/** Must be called from a tap: phones refuse to ask otherwise. */
export async function turnOnAlerts(): Promise<string | null> {
  if ((await Notification.requestPermission()) !== "granted") return "Alerts are blocked. Open your phone's Settings, Notifications, Beto, and allow them.";
  const res = await fetch(PATH);
  const { key, error } = (await res.json().catch(() => ({}))) as { key?: string; error?: string };
  if (!key) return error ?? "Alerts are not ready yet.";
  await worker();
  const registration = await navigator.serviceWorker.ready.catch(() => null);
  const target = registration ?? (await worker());
  const old = await target.pushManager.getSubscription();
  if (old) await old.unsubscribe();
  const sub = await target.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: toBytes(key) });
  const device = isIOS() ? "iPhone or iPad" : /Android/.test(navigator.userAgent) ? "Android" : "Computer";
  const saved = await api(PATH, "POST", { action: "on", subscription: sub.toJSON(), device });
  if (!saved.ok) return saved.data.error ?? "Not saved. Try again.";
  const test = await api(PATH, "POST", { action: "test" });
  return test.ok ? null : test.data.error ?? "The test alert did not go out.";
}

export async function turnOffAlerts() {
  try {
    const registration = await navigator.serviceWorker?.getRegistration("/admin/");
    const sub = await registration?.pushManager.getSubscription();
    if (!sub) return;
    await api(PATH, "POST", { action: "off", endpoint: sub.endpoint });
    await sub.unsubscribe();
  } catch (err) {
    console.error("alerts off:", err);
  }
}

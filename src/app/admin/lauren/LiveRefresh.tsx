"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";

/** Fresh data when the app is opened again, and every 30 s while it is on screen. */
export default function LiveRefresh({ drafts }: { drafts: number }) {
  const router = useRouter();

  useEffect(() => {
    const refresh = () => {
      // Never under someone's fingers: a form being filled in is left alone.
      const el = document.activeElement;
      const typing = el instanceof HTMLInputElement || el instanceof HTMLTextAreaElement || el instanceof HTMLSelectElement;
      if (document.visibilityState === "visible" && !typing) router.refresh();
    };
    document.addEventListener("visibilitychange", refresh);
    const timer = setInterval(refresh, 30_000);
    return () => {
      document.removeEventListener("visibilitychange", refresh);
      clearInterval(timer);
    };
  }, [router]);

  // The number on the app's icon.
  useEffect(() => {
    const nav = navigator as Navigator & { setAppBadge?: (n: number) => Promise<void>; clearAppBadge?: () => Promise<void> };
    (drafts > 0 ? nav.setAppBadge?.(drafts) : nav.clearAppBadge?.())?.catch(() => {});
  }, [drafts]);

  return null;
}

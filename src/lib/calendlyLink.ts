"use client";

import { useSyncExternalStore } from "react";
import { getAttribution, type Attribution } from "@/lib/attribution";

export const CALENDLY_URL = "https://calendly.com/betojewlz";

/**
 * Calendly keeps the utm_* of the booking link with each booking (the
 * invitee's "tracking"). The office agent copies it into
 * clients.attribution, so Rayane sees where every booking came from
 * (Rayane, 7 déc. 2026 : « je sais exactement d'où viennent les clients »).
 *
 * A booking made from the site keeps the visit's own source (Instagram,
 * an ad, Google…) and says which page of the site it went through:
 *   utm_source   visit source (instagram, facebook, google.com, direct…)
 *   utm_medium   visit medium (bio, paid…)
 *   utm_campaign visit campaign
 *   utm_term     Meta ad, or ad set
 *   utm_content  "site:" + the page where the button was clicked
 * Links used outside the site (Instagram bio, emails, texts…) carry their
 * own utm_source / utm_medium: docs/business-ops-brief.md §6.
 */
export function calendlyUrl(
  base: string,
  opts: { name?: string; email?: string; visit?: Attribution | null; page?: string } = {}
) {
  const url = new URL(base);
  const set = (key: string, value?: string) => {
    const v = value?.trim();
    // Calendly ignores values over 255 characters.
    if (v) url.searchParams.set(key, v.slice(0, 200));
  };
  set("name", opts.name);
  set("email", opts.email);
  set("utm_source", opts.visit?.source || "direct");
  set("utm_medium", opts.visit?.medium);
  set("utm_campaign", opts.visit?.campaign);
  set("utm_term", opts.visit?.ad || opts.visit?.adset);
  set("utm_content", opts.page ? `site:${opts.page}` : "site");
  return url.toString();
}

type Prefill = { name?: string; email?: string };

/** The link with the visit's source, for a link shown only after a click or a form. */
export function calendlyUrlForVisit(base: string = CALENDLY_URL, prefill: Prefill = {}) {
  if (typeof window === "undefined") return calendlyUrl(base, prefill);
  return calendlyUrl(base, { ...prefill, visit: getAttribution(), page: window.location.pathname });
}

const noSubscribe = () => () => {};

/**
 * Same link for any rendered page. The server render (and hydration) uses
 * the plain "site" link, so the markup matches; the browser render then
 * adds the visit's source.
 */
export function useCalendlyUrl(base: string = CALENDLY_URL, prefill: Prefill = {}) {
  const inBrowser = useSyncExternalStore(noSubscribe, () => true, () => false);
  return inBrowser ? calendlyUrlForVisit(base, prefill) : calendlyUrl(base, prefill);
}

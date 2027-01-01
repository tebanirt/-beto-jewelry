import type { Client } from "@/lib/supabase";
import { balanceDue, type Order } from "@/lib/workspace";

/** Who has the ball right now. */
export type NextOwner = "lauren" | "client" | "ryan" | "workshop";

export interface ClientCard {
  client_id: string;
  /** Where we are, in one or two sentences. */
  headline: string | null;
  next_step: string | null;
  next_owner: NextOwner | null;
  due_on: string | null;
  /** Surprise, no email, discreet… always shown first. */
  careful: string | null;
  updated_at: string;
  updated_by: string | null;
}

export const OWNERS: { value: NextOwner; group: string; short: string }[] = [
  { value: "lauren", group: "Your turn", short: "You" },
  { value: "client", group: "Waiting for the client", short: "Client" },
  { value: "ryan", group: "With Ryan", short: "Ryan" },
  { value: "workshop", group: "At the workshop", short: "Workshop" },
];

export const STAGES = ["Deposit", "3D design", "Being made", "Ready", "Handed over"] as const;

const MAKING: Client["status"][] = ["depot_recu", "design", "production"];
/** A merged duplicate keeps its old status: it is not a ring being made. */
export const inTheMaking = (c: Client) => MAKING.includes(c.status) && !/DOUBLON fusionné/i.test(c.notes ?? "");

/** The order being worked on: the newest one that is not delivered or cancelled. */
export function currentOrder(orders: Order[]): Order | undefined {
  return orders.find((o) => o.status !== "delivered" && o.status !== "cancelled") ?? orders.find((o) => o.status !== "cancelled");
}

export function stageOf(client: Client, order: Order | undefined): number {
  if (client.status === "livre") return 4;
  if (order?.status === "ready") return 3;
  if (client.status === "production" || order?.status === "production") return 2;
  if (client.status === "design" || order?.status === "design") return 1;
  return client.status === "depot_recu" ? 0 : -1;
}

/** Nobody wrote a next step yet: say the obvious one from the order itself. */
export function nextStepOf(client: Client, order: Order | undefined, card: ClientCard | undefined) {
  if (card?.next_step) return { text: card.next_step, owner: card.next_owner ?? "lauren", due: card.due_on, written: true };
  const stage = stageOf(client, order);
  const balance = order ? balanceDue(order) : null;
  if (stage === 3) return { text: balance && balance > 0 ? "Book the pickup and collect the balance" : "Book the pickup", owner: "lauren" as const, due: null, written: false };
  if (stage === 2) return { text: "Ring is being made", owner: "workshop" as const, due: order?.promised_date ?? null, written: false };
  return { text: "3D design to finish", owner: "ryan" as const, due: order?.promised_date ?? null, written: false };
}

/** Inside a sentence: "last contact yesterday". */
export const inSentence = (label: string) => (/^(Today|Tomorrow|Yesterday)$/.test(label) ? label.toLowerCase() : label);

const TZ = "America/Toronto";
export const todayISO = (now = new Date()) => now.toLocaleDateString("en-CA", { timeZone: TZ });

/** "Today", "Tomorrow", "Mon, Jan 11". `iso` is a date or a date and time. */
export function dayLabel(iso: string, now = new Date()) {
  const day = iso.length === 10 ? iso : todayISO(new Date(iso));
  const diff = Math.round((Date.parse(`${day}T12:00:00Z`) - Date.parse(`${todayISO(now)}T12:00:00Z`)) / 86400000);
  if (diff === 0) return "Today";
  if (diff === 1) return "Tomorrow";
  if (diff === -1) return "Yesterday";
  const d = new Date(`${day}T12:00:00Z`);
  const sameYear = day.slice(0, 4) === todayISO(now).slice(0, 4) || Math.abs(diff) < 180;
  return d.toLocaleDateString("en-US", { weekday: "short", month: "short", day: "numeric", ...(sameYear ? {} : { year: "numeric" }), timeZone: "UTC" });
}

export const timeLabel = (iso: string) =>
  new Date(iso).toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit", timeZone: TZ }).toLowerCase();

export function agoLabel(iso: string, now = new Date()) {
  const min = Math.max(0, Math.round((now.getTime() - Date.parse(iso)) / 60000));
  if (min < 1) return "just now";
  if (min < 60) return `${min} min ago`;
  if (min < 24 * 60) return `${Math.round(min / 60)} h ago`;
  const days = Math.round(min / 1440);
  return `${days} day${days === 1 ? "" : "s"} ago`;
}

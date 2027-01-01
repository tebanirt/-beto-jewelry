import { getSupabaseAdmin, type Client, type Submission } from "@/lib/supabase";
import type { Order } from "@/lib/workspace";
import type { ClientCard } from "@/lib/making";
import type { AppDraft } from "@/lib/drafts";
import type { AppRequest } from "@/lib/ask";

/** Clients and their orders (with payments). Errors are returned, never swallowed. */
export async function loadWorkspace(): Promise<{ clients: Client[]; orders: Order[]; error: string | null }> {
  try {
    const supabase = getSupabaseAdmin();
    const [clients, orders] = await Promise.all([
      supabase.from("clients").select("*").order("updated_at", { ascending: false }),
      supabase.from("orders").select("*, payments(*)").order("created_at", { ascending: false }),
    ]);
    const error = clients.error?.message ?? orders.error?.message ?? null;
    return { clients: (clients.data ?? []) as Client[], orders: (orders.data ?? []) as Order[], error };
  } catch (err) {
    return { clients: [], orders: [], error: err instanceof Error ? err.message : "Database unavailable" };
  }
}

export interface Meeting {
  event_id: string;
  client_id: string | null;
  title: string;
  starts_at: string;
  ends_at: string | null;
  place: string | null;
}

/** Drafts still in Gmail, upcoming meetings and next steps: what the phone app adds to the CRM. */
export async function loadApp(): Promise<{
  drafts: AppDraft[];
  meetings: Meeting[];
  cards: Map<string, ClientCard>;
  lastSync: string | null;
  /** Questions about the day, not about one client. */
  requests: AppRequest[];
  claudeReady: boolean;
  error: string | null;
}> {
  try {
    const db = getSupabaseAdmin();
    const [drafts, meetings, cards, state, requests] = await Promise.all([
      db.from("app_drafts").select("*").in("status", ["open", "sending"]).order("written_at", { ascending: false }),
      db.from("app_events").select("*").gte("starts_at", new Date(Date.now() - 2 * 3600 * 1000).toISOString()).order("starts_at"),
      db.from("client_cards").select("*"),
      db.from("app_state").select("last_sync_at, ai_url, ai_token").eq("id", 1).maybeSingle(),
      db.from("app_requests").select("*").is("client_id", null).order("created_at", { ascending: false }).limit(2),
    ]);
    const error = drafts.error ?? meetings.error ?? cards.error ?? state.error ?? requests.error;
    return {
      drafts: (drafts.data ?? []) as AppDraft[],
      meetings: (meetings.data ?? []) as Meeting[],
      cards: new Map(((cards.data ?? []) as ClientCard[]).map((c) => [c.client_id, c])),
      lastSync: (state.data?.last_sync_at as string | undefined) ?? null,
      requests: (requests.data ?? []) as AppRequest[],
      claudeReady: !!(state.data?.ai_url && state.data.ai_token),
      error: error?.message ?? null,
    };
  } catch (err) {
    return { drafts: [], meetings: [], cards: new Map(), lastSync: null, requests: [], claudeReady: false, error: err instanceof Error ? err.message : "Database unavailable" };
  }
}

export interface Stone {
  id: string;
  order_id: string | null;
  categorie: string;
  description: string;
  statut: string;
  arrivee_prevue: string | null;
}

/** Everything about one client, in one trip. */
export async function loadClient(id: string) {
  const db = getSupabaseAdmin();
  const [client, orders, submissions, card, meetings, requests, state] = await Promise.all([
    db.from("clients").select("*").eq("id", id).maybeSingle<Client>(),
    db.from("orders").select("*, payments(*)").eq("client_id", id).order("created_at", { ascending: false }),
    db.from("submissions").select("*").eq("client_id", id).order("created_at", { ascending: false }),
    db.from("client_cards").select("*").eq("client_id", id).maybeSingle<ClientCard>(),
    db.from("app_events").select("*").eq("client_id", id).order("starts_at"),
    db.from("app_requests").select("*").eq("client_id", id).order("created_at", { ascending: false }).limit(3),
    db.from("app_state").select("ai_url, ai_token").eq("id", 1).maybeSingle(),
  ]);
  const error = client.error ?? orders.error ?? submissions.error ?? card.error ?? meetings.error ?? requests.error ?? state.error;
  const orderRows = (orders.data ?? []) as Order[];
  const email = client.data?.email?.toLowerCase();
  const [stones, drafts] = await Promise.all([
    orderRows.length
      ? db.from("suivi_pierres").select("id, order_id, categorie, description, statut, arrivee_prevue").in("order_id", orderRows.map((o) => o.id))
      : Promise.resolve({ data: [], error: null }),
    email
      ? db.from("app_drafts").select("*").in("status", ["open", "sending"]).eq("to_email", email)
      : Promise.resolve({ data: [], error: null }),
  ]);
  return {
    client: client.data,
    orders: orderRows,
    submissions: (submissions.data ?? []) as Submission[],
    card: card.data ?? undefined,
    meetings: (meetings.data ?? []) as Meeting[],
    stones: (stones.data ?? []) as Stone[],
    drafts: (drafts.data ?? []) as AppDraft[],
    requests: (requests.data ?? []) as AppRequest[],
    claudeReady: !!(state.data?.ai_url && state.data.ai_token),
    error: (error ?? stones.error ?? drafts.error)?.message ?? null,
  };
}

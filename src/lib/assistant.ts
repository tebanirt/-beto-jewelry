import { getSupabaseAdmin } from "@/lib/supabase";

/** Server side of "Ask Claude" (see lib/ask.ts). The token never goes to the browser. */
export async function assistantSetup(): Promise<{ url: string | null; token: string | null }> {
  const { data, error } = await getSupabaseAdmin().from("app_state").select("ai_url, ai_token").eq("id", 1).maybeSingle();
  if (error) throw error;
  return { url: (data?.ai_url as string | undefined) ?? null, token: (data?.ai_token as string | undefined) ?? null };
}

/** Starts the task. Only the id of the question leaves the site, never a client's details. */
export async function wakeClaude(url: string, token: string, text: string): Promise<{ ok: boolean; status: number }> {
  try {
    const res = await fetch(url, {
      method: "POST",
      headers: {
        authorization: `Bearer ${token}`,
        "anthropic-beta": "experimental-cc-routine-2026-04-01",
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
      },
      body: JSON.stringify({ text }),
      signal: AbortSignal.timeout(15_000),
      cache: "no-store",
    });
    if (!res.ok) console.error("claude task refused:", res.status, (await res.text()).slice(0, 300));
    return { ok: res.ok, status: res.status };
  } catch (err) {
    console.error("claude task unreachable:", err);
    return { ok: false, status: 0 };
  }
}

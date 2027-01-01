import type { Metadata, Viewport } from "next";
import { redirect } from "next/navigation";
import { getAdminSession } from "@/lib/adminSession";
import { getSupabaseAdmin } from "@/lib/supabase";
import { waiting, type AppDraft } from "@/lib/drafts";
import WorkspaceNav from "./WorkspaceNav";
import LiveRefresh from "./LiveRefresh";

export const dynamic = "force-dynamic";

export const metadata: Metadata = { title: { default: "Beto", template: "%s | Beto" } };
export const viewport: Viewport = { themeColor: "#F6F3EE", width: "device-width", initialScale: 1, viewportFit: "cover" };

export default async function LaurenLayout({ children }: { children: React.ReactNode }) {
  const session = await getAdminSession();
  if (!session) redirect("/admin/login");

  const { data, error } = await getSupabaseAdmin().from("app_drafts").select("status, snoozed_until").eq("status", "open");
  if (error) console.error("draft count error:", error);
  const count = ((data ?? []) as AppDraft[]).filter((d) => waiting(d)).length;

  return (
    <section
      className="min-h-screen bg-beto-offwhite"
      style={{ paddingTop: "calc(env(safe-area-inset-top) + 0.75rem)", paddingBottom: "calc(env(safe-area-inset-bottom) + 6.5rem)" }}
    >
      <div className="max-w-2xl mx-auto px-4">
        <WorkspaceNav name={session.name} isOwner={session.role === "owner"} drafts={count} />
        {children}
      </div>
      <LiveRefresh drafts={count} />
    </section>
  );
}

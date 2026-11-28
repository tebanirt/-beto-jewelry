import Link from "next/link";
import { getSupabaseAdmin } from "@/lib/supabase";
import AdminShell, { Card, SectionTitle } from "../AdminShell";
import DecisionControls from "./DecisionControls";

export const dynamic = "force-dynamic";

/**
 * « À décider par Rayane » (charte d'autonomie, 28 nov. 2026) : toutes les
 * questions des agents et des conversations, au même endroit, pour y répondre
 * en lot une fois par jour. Aussi le registre des abonnements.
 * Lauren voit tout, marges comprises (décision de Rayane du 28 nov. 2026).
 */

type Decision = {
  id: string;
  created_at: string;
  sujet: string;
  question: string;
  recommandation: string | null;
  options: unknown;
  categorie: string;
  client_id: string | null;
  urgent: boolean;
  echeance: string | null;
  statut: "ouverte" | "repondue" | "annulee";
  reponse: string | null;
  repondu_par: string | null;
  repondu_at: string | null;
};

type Abonnement = {
  id: string;
  nom: string;
  usage: string | null;
  montant: number | null;
  devise: string;
  frequence: string;
  carte: string;
  prochain_renouvellement: string | null;
  plan: "garder" | "annuler" | "a_decider";
  notes: string | null;
};

const CATEGORIES: Record<string, string> = {
  argent: "Argent",
  client: "Client",
  site: "Site",
  production: "Production",
  abonnement: "Abonnement",
  autre: "Autre",
};

const PLANS: Record<Abonnement["plan"], { label: string; className: string }> = {
  garder: { label: "Garder", className: "bg-emerald-50 text-emerald-800 border-emerald-200" },
  annuler: { label: "Annuler", className: "bg-red-50 text-red-800 border-red-200" },
  a_decider: { label: "À décider", className: "bg-amber-50 text-amber-800 border-amber-200" },
};

const CARTES: Record<string, string> = { personnelle: "Carte perso", entreprise: "Carte entreprise", inconnue: "Carte ?" };

const dateFr = (iso: string) =>
  new Date(iso.length === 10 ? `${iso}T12:00:00` : iso).toLocaleDateString("fr-CA", {
    day: "numeric",
    month: "short",
    timeZone: "America/Toronto",
  });

function daysUntil(isoDate: string) {
  const target = new Date(`${isoDate}T12:00:00`).getTime();
  return Math.round((target - Date.now()) / 86400000);
}

async function load() {
  const supabase = getSupabaseAdmin();
  const since = new Date(Date.now() - 14 * 86400000).toISOString();
  const [open, done, subs] = await Promise.all([
    supabase.from("decisions").select("*").eq("statut", "ouverte").order("urgent", { ascending: false }).order("created_at"),
    supabase.from("decisions").select("*").neq("statut", "ouverte").gte("repondu_at", since).order("repondu_at", { ascending: false }).limit(30),
    supabase.from("abonnements").select("*").order("prochain_renouvellement", { ascending: true, nullsFirst: false }),
  ]);
  const error = open.error?.message || done.error?.message || subs.error?.message || null;
  if (error) console.error("decisions page load error:", error);
  return {
    open: (open.data ?? []) as Decision[],
    done: (done.data ?? []) as Decision[],
    subs: (subs.data ?? []) as Abonnement[],
    error,
  };
}

function asOptions(value: unknown): string[] {
  return Array.isArray(value) ? value.filter((v): v is string => typeof v === "string" && v.trim().length > 0) : [];
}

export default async function DecisionsPage() {
  const { open, done, subs, error } = await load();

  return (
    <AdminShell
      active="decisions"
      eyebrow="Charte d'autonomie"
      title="À décider"
      subtitle="Tout ce qui attend ton avis, au même endroit. Réponds en lot une fois par jour ; le reste avance sans toi."
    >
      {error && (
        <p role="alert" className="mb-6 text-sm text-red-700">
          Une partie des données n&apos;a pas pu être chargée ({error}).
        </p>
      )}

      <SectionTitle note={open.length === 0 ? "Rien n'attend ta réponse." : undefined}>
        {open.length} décision{open.length > 1 ? "s" : ""} en attente
      </SectionTitle>
      <div className="space-y-4 mb-12">
        {open.map((d) => (
          <Card key={d.id} className={`p-5 sm:p-6 ${d.urgent ? "border-l-4 border-l-red-600" : ""}`}>
            <div className="flex flex-wrap items-center gap-x-3 gap-y-1 text-xs text-beto-gray-light">
              <span className="text-label text-beto-gold">{CATEGORIES[d.categorie] ?? d.categorie}</span>
              {d.urgent && <span className="font-medium text-red-700">Urgent</span>}
              <span>Ajoutée le {dateFr(d.created_at)}</span>
              {d.echeance && <span>Avant le {dateFr(d.echeance)}</span>}
              {d.client_id && (
                <Link href={`/admin/clients/${d.client_id}`} className="underline hover:text-beto-black">
                  Fiche client
                </Link>
              )}
            </div>
            <h2 className="font-display text-2xl mt-2 text-balance">{d.sujet}</h2>
            <p className="text-sm text-beto-black mt-2 max-w-3xl">{d.question}</p>
            {d.recommandation && (
              <p className="text-sm mt-3 max-w-3xl">
                <span className="text-beto-gold-dark font-medium">Ma recommandation : </span>
                {d.recommandation}
              </p>
            )}
            <DecisionControls id={d.id} options={asOptions(d.options)} />
          </Card>
        ))}
      </div>

      <SectionTitle note="Le plan décidé s'applique sans redemander. Toute hausse de prix t'est signalée.">Abonnements</SectionTitle>
      <Card className="mb-12 overflow-x-auto">
        {subs.length === 0 ? (
          <p className="p-5 text-sm text-beto-gray">Aucun abonnement enregistré.</p>
        ) : (
          <table className="w-full text-sm">
            <thead>
              <tr className="text-left text-xs uppercase tracking-wide text-beto-gray border-b border-beto-gray-subtle">
                <th className="px-4 py-3 font-medium">Abonnement</th>
                <th className="px-4 py-3 font-medium">Montant</th>
                <th className="px-4 py-3 font-medium">Carte</th>
                <th className="px-4 py-3 font-medium">Renouvellement</th>
                <th className="px-4 py-3 font-medium">Plan</th>
              </tr>
            </thead>
            <tbody>
              {subs.map((s) => {
                const left = s.prochain_renouvellement ? daysUntil(s.prochain_renouvellement) : null;
                const soon = left !== null && left <= 10;
                return (
                  <tr key={s.id} className="border-b border-beto-gray-subtle/60 last:border-0 align-top">
                    <td className="px-4 py-3 min-w-[14rem]">
                      <p className="font-medium">{s.nom}</p>
                      {s.usage && <p className="text-xs text-beto-gray-light mt-0.5">{s.usage}</p>}
                      {s.notes && <p className="text-xs text-beto-gray mt-1 max-w-md">{s.notes}</p>}
                    </td>
                    <td className="px-4 py-3 whitespace-nowrap tabular-nums">
                      {s.montant !== null ? `${Number(s.montant).toLocaleString("fr-CA", { minimumFractionDigits: 2 })} ${s.devise}` : "À compléter"}
                      <span className="block text-xs text-beto-gray-light">{s.frequence}</span>
                    </td>
                    <td className="px-4 py-3 whitespace-nowrap">{CARTES[s.carte] ?? s.carte}</td>
                    <td className={`px-4 py-3 whitespace-nowrap ${soon ? "text-red-700 font-medium" : ""}`}>
                      {s.prochain_renouvellement ? (
                        <>
                          {dateFr(s.prochain_renouvellement)}
                          <span className="block text-xs font-normal text-beto-gray-light">
                            {left !== null && left >= 0 ? `dans ${left} j` : "date passée"}
                          </span>
                        </>
                      ) : (
                        "À compléter"
                      )}
                    </td>
                    <td className="px-4 py-3">
                      <span className={`inline-block text-xs border px-2 py-0.5 ${PLANS[s.plan].className}`}>{PLANS[s.plan].label}</span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        )}
      </Card>

      {done.length > 0 && (
        <>
          <SectionTitle note="14 derniers jours">Déjà répondu</SectionTitle>
          <Card className="divide-y divide-beto-gray-subtle/60">
            {done.map((d) => (
              <div key={d.id} className="px-5 py-3 text-sm flex flex-wrap justify-between gap-x-6 gap-y-1">
                <span className="min-w-0">
                  <span className="font-medium">{d.sujet}</span>
                  <span className="text-beto-gray"> — {d.statut === "annulee" ? "plus nécessaire" : d.reponse}</span>
                </span>
                <span className="text-xs text-beto-gray-light whitespace-nowrap">
                  {d.repondu_par} · {d.repondu_at ? dateFr(d.repondu_at) : ""}
                </span>
              </div>
            ))}
          </Card>
        </>
      )}
    </AdminShell>
  );
}

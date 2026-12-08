import { redirect } from "next/navigation";
import { getAdminSession } from "@/lib/adminSession";
import AdminShell from "../AdminShell";
import Entrainement from "./Entrainement";

export const dynamic = "force-dynamic";
export const metadata = { title: "Entraînement du soir" };

/** Section personnelle de Rayane : réservée au propriétaire, jamais visible de Lauren. */
export default async function PersoPage() {
  const session = await getAdminSession();
  if (session?.role !== "owner") redirect("/admin/lauren");

  return (
    <AdminShell
      active="perso"
      eyebrow="Perso"
      title="Entraînement du soir"
      subtitle="Ta séance du jour, exercice par exercice. Visible par toi seulement."
    >
      <Entrainement />
    </AdminShell>
  );
}

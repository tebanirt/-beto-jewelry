import type { Metadata } from "next";
import "../globals.css";
import SiteRoot from "@/components/layout/SiteRoot";
import { metadata as siteMetadata } from "@/app/(fr)/layout";

// Mise en page racine de l'espace admin : le site en a une par langue, (fr) et (en), et /admin
// reste à sa place, hors de ces deux groupes.
export const metadata: Metadata = {
  ...siteMetadata,
  robots: { index: false, follow: false },
  // Installable on a phone (Lauren's app). Here rather than on /admin/lauren
  // only: the login page is often the one on screen when it is installed.
  manifest: "/bureau.webmanifest",
  appleWebApp: { capable: true, title: "Beto", statusBarStyle: "default" },
};

export { viewport } from "@/app/(fr)/layout";

export default function AdminLayout({ children }: { children: React.ReactNode }) {
  return <SiteRoot lang="fr">{children}</SiteRoot>;
}

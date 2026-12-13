import "./globals.css";
import type { Metadata } from "next";
import Link from "next/link";
import SiteRoot from "@/components/layout/SiteRoot";

// Avec deux mises en page racines (français et anglais), Next a besoin de cette page 404 globale.
export const metadata: Metadata = {
  title: "Page introuvable | Beto Jewelry",
  robots: { index: false, follow: true },
};

export default function GlobalNotFound() {
  return (
    <SiteRoot lang="fr">
      <section className="mx-auto max-w-2xl px-4 py-32 text-center">
        <p className="text-sm uppercase tracking-[0.2em] text-beto-black/60">404</p>
        <h1 className="mt-4 text-4xl">Cette page n’existe pas.</h1>
        <p className="mt-4 text-beto-black/70" lang="en">This page does not exist.</p>
        <p className="mt-10 flex flex-wrap justify-center gap-6">
          <Link href="/" className="underline underline-offset-4">Retour à l’accueil</Link>
          <Link href="/en" className="underline underline-offset-4" lang="en">Back to home</Link>
        </p>
      </section>
    </SiteRoot>
  );
}

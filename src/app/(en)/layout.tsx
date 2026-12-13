import type { Metadata, Viewport } from "next";
import "../globals.css";
import SiteRoot from "@/components/layout/SiteRoot";

// Mise en page racine des pages anglaises (/en) : <html lang="en-CA"> rendu par le serveur.
export const metadata: Metadata = {
  metadataBase: new URL("https://betojewelry.com"),
  title: {
    default: "Beto Jewelry | Custom Engagement Rings in Montreal",
    template: "%s | Beto Jewelry",
  },
  description:
    "Custom engagement rings and fine jewelry in Montreal, designed with you by certified goldsmith Rayane Tebani. 3D rendering in 48 hours, engagement ring ready in about two weeks.",
  authors: [{ name: "Beto Jewelry" }],
  creator: "Beto Jewelry",
  openGraph: {
    type: "website",
    locale: "en_CA",
    alternateLocale: "fr_CA",
    url: "https://betojewelry.com/en",
    siteName: "Beto Jewelry",
    title: "Beto Jewelry | Custom Engagement Rings in Montreal",
    description:
      "Custom engagement rings in Montreal. Every ring is designed with you, directly by the jeweller who makes it.",
    images: [
      {
        url: "/og-image.jpg",
        width: 1200,
        height: 630,
        alt: "Beto Jewelry — Custom engagement rings, Montreal",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Beto Jewelry | Custom Engagement Rings in Montreal",
    description:
      "Custom engagement rings in Montreal. Every ring is designed with you, directly by the jeweller who makes it.",
    images: ["/og-image.jpg"],
  },
  robots: {
    index: true,
    follow: true,
    googleBot: { index: true, follow: true },
  },
  verification: {
    google: "kpg9jk6NmaZ_4iU-IHPSq6IIOIYFPn-nJiEk_4bTJM8",
  },
};

export const viewport: Viewport = {
  themeColor: "#0F0E0C",
  width: "device-width",
  initialScale: 1,
};

export default function EnglishRootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return <SiteRoot lang="en">{children}</SiteRoot>;
}

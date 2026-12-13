import type { Metadata, Viewport } from "next";
import "../globals.css";
import SiteRoot from "@/components/layout/SiteRoot";

export const metadata: Metadata = {
  metadataBase: new URL("https://betojewelry.com"),
  title: {
    default: "Beto Jewelry | Bagues de fiançailles sur mesure à Montréal",
    template: "%s | Beto Jewelry",
  },
  description:
    "Bagues de fiançailles et bijoux sur mesure à Montréal, dessinés avec vous par le joaillier diplômé Rayane Tebani. Rendu 3D en 48 heures, bague de fiançailles prête en environ deux semaines.",
  authors: [{ name: "Beto Jewelry" }],
  creator: "Beto Jewelry",
  openGraph: {
    type: "website",
    locale: "fr_CA",
    alternateLocale: "en_CA",
    url: "https://betojewelry.com",
    siteName: "Beto Jewelry",
    title: "Beto Jewelry | Bagues de fiançailles sur mesure à Montréal",
    description:
      "Bagues de fiançailles sur mesure à Montréal. Chaque bague est dessinée avec vous, directement par le joaillier qui la fabrique.",
    images: [
      {
        url: "/og-image.jpg",
        width: 1200,
        height: 630,
        alt: "Beto Jewelry — Bagues de fiançailles sur mesure, Montréal",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Beto Jewelry | Bagues de fiançailles sur mesure à Montréal",
    description:
      "Bagues de fiançailles sur mesure à Montréal. Chaque bague est dessinée avec vous, directement par le joaillier qui la fabrique.",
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

export default function FrenchRootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return <SiteRoot lang="fr">{children}</SiteRoot>;
}

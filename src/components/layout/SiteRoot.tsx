// Coquille commune aux deux mises en page racines : (fr) pour le français à la racine,
// (en) pour /en. Chaque langue a son propre <html lang>, rendu par le serveur : Google et les
// robots des IA, qui ne lancent pas toujours JavaScript, lisent ainsi la bonne langue.
import { Bodoni_Moda, Jost } from "next/font/google";
import Navigation from "@/components/layout/Navigation";
import Footer from "@/components/layout/Footer";
import Analytics from "@/components/analytics/Analytics";
import AttributionCapture from "@/components/analytics/AttributionCapture";
import HideOnAdmin from "@/components/layout/HideOnAdmin";
import StickyBookBar from "@/components/layout/StickyBookBar";

// Système visuel « Site 50 000 $ » : Bodoni Moda pour les titres (avec l'axe
// de taille optique), Jost pour le texte et l'interface.
const bodoni = Bodoni_Moda({
  variable: "--font-bodoni",
  subsets: ["latin", "latin-ext"],
  style: ["normal", "italic"],
  axes: ["opsz"],
  display: "swap",
});

const jost = Jost({
  variable: "--font-jost",
  subsets: ["latin", "latin-ext"],
  weight: ["300", "400", "500"],
  display: "swap",
});

function businessJsonLd(lang: "fr" | "en") {
  const fr = lang === "fr";
  return {
  "@context": "https://schema.org",
  "@type": ["JewelryStore", "LocalBusiness"],
  "@id": "https://betojewelry.com/#business",
  name: "Beto Jewelry",
  description: fr
    ? "Bagues de fiançailles, alliances et bijoux sur mesure à Montréal, dessinés avec vous par le joaillier diplômé Rayane Tebani. Rendu 3D en 48 heures, bague de fiançailles prête en environ deux semaines."
    : "Custom engagement rings, wedding bands and fine jewelry in Montreal, designed with you by certified goldsmith Rayane Tebani. 3D CAD rendering in 48 hours, engagement rings delivered in about two weeks.",
  inLanguage: fr ? "fr-CA" : "en-CA",
  url: fr ? "https://betojewelry.com" : "https://betojewelry.com/en",
  logo: "https://betojewelry.com/logo.png",
  image: "https://betojewelry.com/og-image.jpg",
  email: "betojewlz@gmail.com",
  telephone: "+1-438-874-5759",
  priceRange: "$$$",
  currenciesAccepted: "CAD",
  paymentAccepted: "Credit Card, Bank Transfer, Installments",
  knowsLanguage: ["en", "fr"],
  address: {
    "@type": "PostalAddress",
    addressLocality: "Montreal",
    addressRegion: "QC",
    addressCountry: "CA",
  },
  geo: {
    "@type": "GeoCoordinates",
    latitude: 45.5019,
    longitude: -73.5674,
  },
  areaServed: [
    { "@type": "City", name: "Montreal" },
    { "@type": "AdministrativeArea", name: "Quebec" },
    { "@type": "Country", name: "Canada" },
  ],
  openingHoursSpecification: {
    "@type": "OpeningHoursSpecification",
    dayOfWeek: ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    opens: "10:00",
    closes: "18:00",
    description: fr
      ? "Sur rendez-vous : dans l'un de nos deux bureaux privés à Montréal ou en vidéoconférence."
      : "By appointment: in one of our two private offices in Montreal or by video call.",
  },
  founder: {
    "@type": "Person",
    name: "Rayane Tebani",
    jobTitle: "Goldsmith & Founder",
    description:
      "Certified goldsmith trained in jewellery-making at the École des métiers du Sud-Ouest-de-Montréal (CSSDM). 500+ designs created over his career.",
    knowsAbout: [
      "Custom engagement rings",
      "Diamond selection",
      "CAD jewellery design",
      "Wedding bands",
    ],
  },
  makesOffer: {
    "@type": "Offer",
    priceCurrency: "CAD",
    priceSpecification: {
      "@type": "PriceSpecification",
      minPrice: 2000,
      priceCurrency: "CAD",
      description: "Custom engagement rings typically start around $2,000 CAD including the diamond.",
    },
    itemOffered: {
      "@type": "Service",
      name: "Custom engagement ring design",
      serviceType: "Bespoke jewellery design and manufacturing",
    },
  },
  hasOfferCatalog: {
    "@type": "OfferCatalog",
    name: "Beto Jewelry Services",
    itemListElement: [
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Custom engagement rings" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Custom wedding bands" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Custom fine jewelry" } },
      { "@type": "Offer", itemOffered: { "@type": "Service", name: "Heirloom redesign" } },
    ],
  },
  // Relie le site à la fiche Google (même place_id que le lien d'avis du brief, §6).
  hasMap: "https://www.google.com/maps/place/?q=place_id:ChIJoWCKM2lkjKgRH7il8ZKEJho",
  // Les deux bureaux privés (consultations sur rendez-vous), mêmes adresses que la FAQ et la page contact.
  department: [
    {
      "@type": "JewelryStore",
      "@id": "https://betojewelry.com/#bureau-centre-ville",
      name: fr ? "Beto Jewelry — Bureau privé du centre-ville" : "Beto Jewelry — Downtown private office",
      description: fr ? "Consultations sur rendez-vous seulement." : "Consultations by appointment only.",
      telephone: "+1-438-874-5759",
      address: {
        "@type": "PostalAddress",
        streetAddress: "1188, avenue Union",
        addressLocality: "Montréal",
        addressRegion: "QC",
        postalCode: "H3B 0E5",
        addressCountry: "CA",
      },
    },
    {
      "@type": "JewelryStore",
      "@id": "https://betojewelry.com/#bureau-saint-laurent",
      name: fr ? "Beto Jewelry — Bureau privé de Saint-Laurent" : "Beto Jewelry — Saint-Laurent private office",
      description: fr ? "Consultations sur rendez-vous seulement." : "Consultations by appointment only.",
      telephone: "+1-438-874-5759",
      address: {
        "@type": "PostalAddress",
        streetAddress: "9900, boulevard Cavendish, bureau 200",
        addressLocality: "Saint-Laurent",
        addressRegion: "QC",
        postalCode: "H4M 2V2",
        addressCountry: "CA",
      },
    },
  ],
  sameAs: [
    "https://www.instagram.com/betojewelry",
    "https://www.facebook.com/betojewelry",
    "https://www.tiktok.com/@betojewelry",
    "https://www.google.com/maps/place/?q=place_id:ChIJoWCKM2lkjKgRH7il8ZKEJho",
  ],
};
}

export default function SiteRoot({
  lang,
  children,
}: Readonly<{ lang: "fr" | "en"; children: React.ReactNode }>) {
  return (
    <html
      lang={lang === "fr" ? "fr-CA" : "en-CA"}
      className={`${bodoni.variable} ${jost.variable}`}
      suppressHydrationWarning
    >
      <head>
        {/* Les apparitions au défilement ne masquent le contenu que si JavaScript tourne. */}
        <script dangerouslySetInnerHTML={{ __html: "document.documentElement.classList.add('bj-js')" }} />
      </head>
      <body className="bj-site bg-beto-offwhite text-beto-black antialiased">
        <HideOnAdmin>
          <Analytics />
          <AttributionCapture />
        </HideOnAdmin>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(businessJsonLd(lang)) }}
        />
        <HideOnAdmin>
          <Navigation />
        </HideOnAdmin>
        <main id="contenu" tabIndex={-1} className="outline-none">{children}</main>
        <HideOnAdmin>
          <Footer />
          <StickyBookBar />
        </HideOnAdmin>
      </body>
    </html>
  );
}

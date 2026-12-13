import { SITE } from "@/lib/site-content";

// Données structurées de la FAQ, dans la langue de la page (avant : l'anglais partout).
export default function FaqJsonLd({ lang }: { lang: "fr" | "en" }) {
  const base = lang === "fr" ? "https://betojewelry.com" : "https://betojewelry.com/en";
  const faq = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    inLanguage: lang === "fr" ? "fr-CA" : "en-CA",
    mainEntity: SITE[lang].faq.sections.flatMap((section) =>
      section.items.map((item) => ({
        "@type": "Question",
        name: item.q,
        // Le balisage [libellé](lien) du contenu devient du texte simple.
        acceptedAnswer: { "@type": "Answer", text: item.a.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1") },
      }))
    ),
  };
  const breadcrumb = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: lang === "fr" ? "Accueil" : "Home", item: base },
      { "@type": "ListItem", position: 2, name: "FAQ", item: `${base}/faq` },
    ],
  };
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(faq) }} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumb) }} />
    </>
  );
}

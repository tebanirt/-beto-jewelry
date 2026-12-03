/**
 * Page « Bagues de fiançailles abordables » (demandée par Rayane le 3 déc. 2026).
 * Seulement des faits déjà approuvés dans docs/business-ops-brief.md :
 * repère de prix 2 ct (§6, §10), « à partir d'environ 2 000 $ » (déjà en ligne), naturel « à partir de 6 000 $ » (§3bis),
 * qualité E VVS2 + IGI, dépôt de 250 $ crédité à 100 %, inclusions standard (§5), délais.
 * Jamais le mot « cheap » ni « pas cher » (positionnement luxe moderne) ; aucune mention de crédit sur cette page (§3bis).
 */
export type AffordableCopy = {
  eyebrow: string;
  title: string;
  titleItalic: string;
  subtitle: string;
  introHeading: string;
  introBody: string[];
  pricesLabel: string;
  pricesHeading: string;
  prices: { label: string; value: string; note: string }[];
  pricesNote: string;
  whyLabel: string;
  why: { title: string; body: string }[];
  tipsLabel: string;
  tipsHeading: string;
  tips: { title: string; body: string }[];
  includedLabel: string;
  included: string[];
  faqLabel: string;
  faq: { q: string; a: string }[];
  relatedLabel: string;
  cta: string;
  ctaSecondary: string;
};

export const AFFORDABLE_COPY: Record<"fr" | "en", AffordableCopy> = {
  fr: {
    eyebrow: "Bagues de fiançailles abordables · Montréal",
    title: "Une bague sur mesure,",
    titleItalic: "à un prix juste",
    subtitle:
      "Des bagues de fiançailles en diamant de laboratoire certifié, dessinées avec vous et fabriquées en environ deux semaines. Vous savez exactement ce que vous payez, et pourquoi.",
    introHeading: "Le luxe sur mesure, sans le prix d'une grande bijouterie",
    introBody: [
      "Chez Beto Jewelry, vous travaillez directement avec Rayane Tebani, le joaillier qui dessine votre bague. Pas de vitrine sur rue : vous le rencontrez dans un de nos deux bureaux privés à Montréal, ou par vidéo.",
      "La plupart de nos clients choisissent un diamant de laboratoire. C'est un vrai diamant, de la même matière que le diamant naturel, mais à une fraction du prix. Ça permet une plus grosse pierre et une plus belle qualité pour le même budget.",
    ],
    pricesLabel: "Repères de prix",
    pricesHeading: "Combien coûte une bague de fiançailles sur mesure ?",
    prices: [
      {
        label: "Bague en diamant de laboratoire",
        value: "À partir d'environ 2 000 $",
        note: "Pierre centrale d'au moins 1 carat, certifiée IGI.",
      },
      {
        label: "Solitaire 2 carats, or blanc 18K",
        value: "Environ 2 300 à 2 400 $",
        note: "Diamant de laboratoire rond, couleur E, pureté VVS2.",
      },
      {
        label: "Bague en diamant naturel",
        value: "À partir de 6 000 $",
        note: "Soumission personnalisée en 24 heures.",
      },
    ],
    pricesNote:
      "Prix avant taxes, donnés à titre indicatif. Votre prix exact dépend du carat, du style et du métal, et il est confirmé par écrit avant tout paiement.",
    whyLabel: "Pourquoi nos prix restent accessibles",
    why: [
      {
        title: "Directement avec le joaillier",
        body: "Vous parlez à la personne qui dessine votre bague. Aucun intermédiaire entre vous et votre design.",
      },
      {
        title: "Des bureaux privés, pas une boutique",
        body: "Nous recevons sur rendez-vous. Pas de loyer de boutique sur rue à payer dans le prix de votre bague.",
      },
      {
        title: "Diamants de laboratoire certifiés",
        body: "Couleur E, pureté VVS2, certificat IGI pour toute pierre centrale de 1 carat et plus. La qualité est écrite noir sur blanc.",
      },
      {
        title: "Un prix clair dès le départ",
        body: "Le prix total est confirmé par écrit avant que vous payiez quoi que ce soit, et le dépôt de 250 $ est crédité à 100 % sur votre bague.",
      },
    ],
    tipsLabel: "Conseils de joaillier",
    tipsHeading: "Comment avoir la plus belle bague pour votre budget",
    tips: [
      {
        title: "Choisissez un diamant de laboratoire",
        body: "Pour un même budget, il donne une pierre plus grosse et d'une meilleure qualité qu'un diamant naturel.",
      },
      {
        title: "Pensez à l'or 14K",
        body: "Il est un peu plus résistant et coûte moins cher que l'or 18K, pour un look très semblable.",
      },
      {
        title: "Misez sur la coupe",
        body: "Une forme ovale, poire ou marquise paraît souvent plus grande qu'un rond du même carat.",
      },
      {
        title: "Le solitaire, l'élégance simple",
        body: "Moins de petites pierres, c'est moins de sertissage : le budget va dans la pierre centrale.",
      },
    ],
    includedLabel: "Inclus avec chaque bague",
    included: [
      "Consultation gratuite d'une heure, en personne ou par vidéo",
      "Rendu 3D en environ 48 heures, avec révisions",
      "Certificat IGI pour toute pierre centrale de 1 carat et plus",
      "Rapport gemmologique de la bague, utile pour l'assurance",
      "Gravure personnalisée",
      "Une mise à grandeur offerte après la remise",
      "Nettoyage et polissage à vie",
      "Garantie de 12 mois sur les défauts de fabrication",
    ],
    faqLabel: "Questions fréquentes",
    faq: [
      {
        q: "Quel est le prix d'une bague de fiançailles abordable à Montréal ?",
        a: "Chez Beto Jewelry, une bague de fiançailles sur mesure en diamant de laboratoire commence autour de 2 000 $ avant taxes. Par exemple, un solitaire de 2 carats en or blanc 18K coûte environ 2 300 à 2 400 $ avant taxes.",
      },
      {
        q: "Un diamant de laboratoire, est-ce un vrai diamant ?",
        a: "Oui. Il a la même composition, la même dureté et le même éclat qu'un diamant naturel. Il est seulement créé en laboratoire plutôt qu'extrait d'une mine, ce qui le rend beaucoup plus accessible.",
      },
      {
        q: "Une bague abordable veut-elle dire une qualité moindre ?",
        a: "Non. Nos diamants de laboratoire sont de couleur E et de pureté VVS2, et chaque pierre centrale de 1 carat et plus est certifiée IGI. Vous recevez aussi un rapport gemmologique complet de votre bague.",
      },
      {
        q: "Combien de temps faut-il pour recevoir ma bague ?",
        a: "Votre rendu 3D est prêt en environ 48 heures. Une fois le design approuvé, la fabrication prend environ deux semaines (trois semaines en platine).",
      },
      {
        q: "Comment se passe le paiement ?",
        a: "En trois étapes, sans frais : un dépôt de design de 250 $ plus taxes, crédité à 100 % sur votre bague ; 50 % du prix à l'approbation du rendu 3D ; puis le solde à la remise.",
      },
    ],
    relatedLabel: "Pour aller plus loin",
    cta: "Réserver une consultation gratuite",
    ctaSecondary: "Voir le prix de ma bague",
  },
  en: {
    eyebrow: "Affordable engagement rings · Montreal",
    title: "A custom ring,",
    titleItalic: "at a fair price",
    subtitle:
      "Certified lab-grown diamond engagement rings, designed with you and made in about two weeks. You know exactly what you are paying for, and why.",
    introHeading: "Custom luxury, without the big-store price",
    introBody: [
      "At Beto Jewelry, you work directly with Rayane Tebani, the jeweller who designs your ring. No storefront: you meet him in one of our two private offices in Montreal, or by video.",
      "Most of our clients choose a lab-grown diamond. It is a real diamond, made of the same material as a natural one, for a fraction of the price. That means a larger stone and a higher grade for the same budget.",
    ],
    pricesLabel: "Price guide",
    pricesHeading: "How much does a custom engagement ring cost?",
    prices: [
      {
        label: "Lab-grown diamond ring",
        value: "From about $2,000",
        note: "Centre stone of at least 1 carat, IGI certified.",
      },
      {
        label: "2-carat solitaire, 18K white gold",
        value: "About $2,300 to $2,400",
        note: "Round lab-grown diamond, colour E, clarity VVS2.",
      },
      {
        label: "Natural diamond ring",
        value: "From $6,000",
        note: "Personalized quote within 24 hours.",
      },
    ],
    pricesNote:
      "Prices before taxes, as a guide. Your exact price depends on the carat, style and metal, and it is confirmed in writing before any payment.",
    whyLabel: "Why our prices stay accessible",
    why: [
      {
        title: "Directly with the jeweller",
        body: "You talk to the person who designs your ring. Nobody stands between you and your design.",
      },
      {
        title: "Private offices, not a store",
        body: "We meet by appointment, so there is no storefront rent built into the price of your ring.",
      },
      {
        title: "Certified lab-grown diamonds",
        body: "Colour E, clarity VVS2, and an IGI certificate for every centre stone of 1 carat and more. The quality is in writing.",
      },
      {
        title: "A clear price from the start",
        body: "Your total price is confirmed in writing before you pay anything, and the $250 deposit is 100% credited toward your ring.",
      },
    ],
    tipsLabel: "A jeweller's advice",
    tipsHeading: "How to get the most beautiful ring for your budget",
    tips: [
      {
        title: "Choose a lab-grown diamond",
        body: "For the same budget, it gives you a larger, higher-grade stone than a natural diamond.",
      },
      {
        title: "Consider 14K gold",
        body: "It is slightly more durable and costs less than 18K gold, with a very similar look.",
      },
      {
        title: "Pick the right shape",
        body: "An oval, pear or marquise often looks larger than a round stone of the same carat weight.",
      },
      {
        title: "The solitaire, simple elegance",
        body: "Fewer small stones means less setting work, so more of your budget goes into the centre stone.",
      },
    ],
    includedLabel: "Included with every ring",
    included: [
      "Free one-hour consultation, in person or by video",
      "3D design in about 48 hours, with revisions",
      "IGI certificate for every centre stone of 1 carat and more",
      "Gemological report of your ring, useful for insurance",
      "Custom engraving",
      "One free resizing after delivery",
      "Lifetime cleaning and polishing",
      "12-month warranty on manufacturing defects",
    ],
    faqLabel: "Frequently asked questions",
    faq: [
      {
        q: "How much is an affordable engagement ring in Montreal?",
        a: "At Beto Jewelry, a custom lab-grown diamond engagement ring starts around $2,000 before taxes. For example, a 2-carat solitaire in 18K white gold is about $2,300 to $2,400 before taxes.",
      },
      {
        q: "Is a lab-grown diamond a real diamond?",
        a: "Yes. It has the same composition, hardness and sparkle as a natural diamond. It is grown in a lab instead of mined, which makes it far more accessible.",
      },
      {
        q: "Does affordable mean lower quality?",
        a: "No. Our lab-grown diamonds are colour E and clarity VVS2, and every centre stone of 1 carat and more is IGI certified. You also receive a full gemological report of your ring.",
      },
      {
        q: "How long does it take to get my ring?",
        a: "Your 3D design is ready in about 48 hours. Once you approve it, making the ring takes about two weeks (three weeks in platinum).",
      },
      {
        q: "How does payment work?",
        a: "In three steps, with no fees: a $250 design deposit plus taxes, 100% credited toward your ring; 50% of the price when you approve the 3D design; then the balance at delivery.",
      },
    ],
    relatedLabel: "Read more",
    cta: "Book a free consultation",
    ctaSecondary: "See my ring's price",
  },
};

export const AFFORDABLE_RELATED_SLUGS = [
  "diamant-laboratoire-est-il-vrai-diamant",
  "maximiser-budget-or-vs-diamant-laboratoire",
  "prix-bague-fiancailles-montreal-2026",
  "combien-depenser-mythe-deux-mois-salaire",
];

/** Données structurées FAQ (Google et assistants IA). */
export function affordableFaqJsonLd(lang: "fr" | "en") {
  return {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    inLanguage: lang === "fr" ? "fr-CA" : "en-CA",
    mainEntity: AFFORDABLE_COPY[lang].faq.map((item) => ({
      "@type": "Question",
      name: item.q,
      acceptedAnswer: { "@type": "Answer", text: item.a },
    })),
  };
}

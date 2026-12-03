import type { Metadata } from "next";
import { pageMetadata } from "@/lib/page-meta";
import AffordableContent from "@/app/bagues-de-fiancailles-abordables/AffordableContent";
import { affordableFaqJsonLd } from "@/app/bagues-de-fiancailles-abordables/affordable-copy";

// Version anglaise : même page, textes anglais (la langue vient de l'adresse /en).
export const metadata: Metadata = pageMetadata("/bagues-de-fiancailles-abordables", "en");

export default function AffordableEngagementRingsPage() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(affordableFaqJsonLd("en")) }}
      />
      <AffordableContent />
    </>
  );
}

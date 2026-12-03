import type { Metadata } from "next";
import { pageMetadata } from "@/lib/page-meta";
import AffordableContent from "./AffordableContent";
import { affordableFaqJsonLd } from "./affordable-copy";

export const metadata: Metadata = pageMetadata("/bagues-de-fiancailles-abordables", "fr");

export default function BaguesAbordablesPage() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(affordableFaqJsonLd("fr")) }}
      />
      <AffordableContent />
    </>
  );
}

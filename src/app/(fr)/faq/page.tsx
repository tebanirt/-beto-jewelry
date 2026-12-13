import type { Metadata } from "next";
import { pageMetadata } from "@/lib/page-meta";
import FAQContent from "@/components/site/pages/FaqPage";
import FaqJsonLd from "@/components/site/FaqJsonLd";

export const metadata: Metadata = pageMetadata("/faq", "fr");

export default function FAQPage() {
  return (
    <>
      <FaqJsonLd lang="fr" />
      <FAQContent />
    </>
  );
}

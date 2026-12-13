import type { Metadata } from "next";
import { pageMetadata } from "@/lib/page-meta";
import FAQContent from "@/components/site/pages/FaqPage";
import FaqJsonLd from "@/components/site/FaqJsonLd";

// Version anglaise : mêmes textes en anglais, données structurées en anglais.
export const metadata: Metadata = pageMetadata("/faq", "en");

export default function FAQPageEn() {
  return (
    <>
      <FaqJsonLd lang="en" />
      <FAQContent />
    </>
  );
}

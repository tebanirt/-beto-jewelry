import type { Metadata } from "next";
import { getStylePagesByCategory } from "@/lib/style-pages";
import { styleMetadata } from "@/lib/dynamic-meta";
import Page from "@/app/(fr)/grillz/[style]/page";

export function generateStaticParams() {
  return getStylePagesByCategory("grillz").map((p) => ({ style: p.slug }));
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ style: string }>;
}): Promise<Metadata> {
  const { style } = await params;
  return styleMetadata("grillz", style, "en");
}

export default Page;

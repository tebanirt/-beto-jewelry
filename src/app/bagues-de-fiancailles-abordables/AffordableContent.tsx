"use client";

import Link from "@/components/ui/LocaleLink";
import { ArrowRight, Check } from "lucide-react";
import PageHero from "@/components/shared/PageHero";
import TrustBar from "@/components/shared/TrustBar";
import PrivateOffices from "@/components/shared/PrivateOffices";
import AnimatedSection from "@/components/ui/AnimatedSection";
import Button from "@/components/ui/Button";
import Magnetic from "@/components/ui/Magnetic";
import { useLang } from "@/hooks/useLang";
import { getBlogPost } from "@/lib/blog-posts";
import { AFFORDABLE_COPY, AFFORDABLE_RELATED_SLUGS } from "./affordable-copy";

export default function AffordableContent() {
  const language = useLang();
  const p = AFFORDABLE_COPY[language];

  const related = AFFORDABLE_RELATED_SLUGS.map((slug) => {
    const post = getBlogPost(slug);
    return post ? { slug, title: post[language].title } : null;
  }).filter((x): x is { slug: string; title: string } => x !== null);

  return (
    <>
      <PageHero eyebrow={p.eyebrow} title={p.title} titleItalic={p.titleItalic} subtitle={p.subtitle} />

      <TrustBar />

      <section className="bg-beto-white py-20 lg:py-28">
        <div className="container-beto max-w-3xl">
          <AnimatedSection>
            <h2 className="font-display text-beto-black text-2xl lg:text-3xl font-light mb-6">{p.introHeading}</h2>
            {p.introBody.map((para) => (
              <p key={para} className="text-sm text-beto-gray leading-relaxed mb-4">
                {para}
              </p>
            ))}
          </AnimatedSection>
        </div>
      </section>

      <section className="bg-beto-offwhite py-20 lg:py-28">
        <div className="container-beto">
          <AnimatedSection className="mb-12">
            <p className="text-label text-beto-gold mb-3">{p.pricesLabel}</p>
            <h2 className="font-display text-beto-black text-2xl lg:text-3xl font-light">{p.pricesHeading}</h2>
          </AnimatedSection>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-10">
            {p.prices.map((row, i) => (
              <AnimatedSection key={row.label} delay={i * 0.06}>
                <div className="border-t border-beto-gold/60 pt-5">
                  <h3 className="text-sm text-beto-gray mb-2">{row.label}</h3>
                  <p className="font-display text-beto-black text-2xl font-light mb-2">{row.value}</p>
                  <p className="text-sm text-beto-gray leading-relaxed">{row.note}</p>
                </div>
              </AnimatedSection>
            ))}
          </div>
          <AnimatedSection className="mt-10">
            <p className="text-xs text-beto-gray leading-relaxed max-w-2xl">{p.pricesNote}</p>
          </AnimatedSection>
        </div>
      </section>

      <section className="bg-beto-white py-20 lg:py-28">
        <div className="container-beto">
          <AnimatedSection className="mb-12">
            <p className="text-label text-beto-gold mb-3">{p.whyLabel}</p>
          </AnimatedSection>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-x-12 gap-y-8">
            {p.why.map((row, i) => (
              <AnimatedSection key={row.title} delay={i * 0.05}>
                <div className="border-t border-beto-gray-subtle/40 pt-4">
                  <h3 className="font-display text-beto-black text-base font-normal mb-1">{row.title}</h3>
                  <p className="text-sm text-beto-gray leading-relaxed">{row.body}</p>
                </div>
              </AnimatedSection>
            ))}
          </div>
        </div>
      </section>

      <section className="bg-beto-offwhite py-20 lg:py-28">
        <div className="container-beto">
          <AnimatedSection className="mb-12">
            <p className="text-label text-beto-gold mb-3">{p.tipsLabel}</p>
            <h2 className="font-display text-beto-black text-2xl lg:text-3xl font-light">{p.tipsHeading}</h2>
          </AnimatedSection>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-10">
            {p.tips.map((tip, i) => (
              <AnimatedSection key={tip.title} delay={i * 0.05}>
                <span className="font-display text-3xl text-beto-gray-subtle font-light">{String(i + 1).padStart(2, "0")}</span>
                <h3 className="font-display text-beto-black text-lg font-normal mt-2 mb-2">{tip.title}</h3>
                <p className="text-sm text-beto-gray leading-relaxed">{tip.body}</p>
              </AnimatedSection>
            ))}
          </div>
        </div>
      </section>

      <section className="bg-beto-white py-20 lg:py-28">
        <div className="container-beto max-w-3xl">
          <AnimatedSection className="mb-8">
            <p className="text-label text-beto-gold mb-3">{p.includedLabel}</p>
          </AnimatedSection>
          <ul className="grid grid-cols-1 sm:grid-cols-2 gap-x-10 gap-y-4">
            {p.included.map((item) => (
              <li key={item} className="flex items-start gap-3 text-sm text-beto-gray leading-relaxed">
                <Check size={16} className="text-beto-gold mt-0.5 shrink-0" aria-hidden="true" />
                {item}
              </li>
            ))}
          </ul>
        </div>
      </section>

      <section className="bg-beto-offwhite py-20 lg:py-28">
        <div className="container-beto max-w-3xl">
          <AnimatedSection className="mb-10">
            <p className="text-label text-beto-gold mb-3">{p.faqLabel}</p>
          </AnimatedSection>
          <div className="flex flex-col">
            {p.faq.map((item, i) => (
              <AnimatedSection key={item.q} delay={i * 0.05}>
                <div className="border-b border-beto-gray-subtle/40 py-5">
                  <h3 className="font-display text-beto-black text-lg font-normal mb-2 leading-snug">{item.q}</h3>
                  <p className="text-sm text-beto-gray leading-relaxed">{item.a}</p>
                </div>
              </AnimatedSection>
            ))}
          </div>

          {related.length > 0 && (
            <AnimatedSection className="mt-14">
              <p className="text-label text-beto-gold mb-5">{p.relatedLabel}</p>
              <ul className="flex flex-col gap-3">
                {related.map((r) => (
                  <li key={r.slug}>
                    <Link
                      href={`/blog/${r.slug}`}
                      className="inline-flex items-center gap-1.5 text-sm text-beto-gray hover:text-beto-black transition-colors"
                    >
                      <ArrowRight size={13} className="text-beto-gold" />
                      {r.title}
                    </Link>
                  </li>
                ))}
              </ul>
            </AnimatedSection>
          )}

          <AnimatedSection className="mt-14 pt-12 border-t border-beto-gray-subtle/40 flex flex-col sm:flex-row gap-4">
            <Magnetic>
              <Button href="/design-your-jewelry/consultation" variant="primary" size="lg">
                {p.cta}
              </Button>
            </Magnetic>
            <Magnetic>
              <Button href="/design-your-jewelry/custom-design" variant="secondary" size="lg">
                {p.ctaSecondary}
              </Button>
            </Magnetic>
          </AnimatedSection>
        </div>
      </section>

      <PrivateOffices />
    </>
  );
}

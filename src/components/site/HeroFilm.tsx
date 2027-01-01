"use client";

import Link from "@/components/ui/LocaleLink";
import { useCallback, useEffect, useRef, useState } from "react";
import { LINKS } from "@/lib/site-content";
import Rich from "./Rich";
import { useSite } from "./useSite";
import { ArrowRight, Check, T } from "./ui";

/** Fin de l'ouverture rapide, en secondes : la boucle lente commence ici. */
const LOOP_START = 137 / 24;
/** Le titre arrive pendant que la dernière bague ralentit. */
const TITLE_AT = 116 / 24;
const SEEN_KEY = "bj-film-vu";

/**
 * Accueil plein écran : toutes les bagues tournent sans s'arrêter, puis le
 * titre se pose par-dessus et la rotation devient lente.
 * Le titre est toujours dans la page (Google, lecteurs d'écran). Il est caché
 * par le CSS dès le premier affichage, seulement si le film peut jouer : sans
 * JavaScript ou avec « moins de mouvement », il est visible tout de suite sur
 * l'image fixe, et une animation CSS le montre après 7 s si rien ne répond.
 */
export default function HeroFilm() {
  const { c, language } = useSite();
  const h = c.home;
  const ref = useRef<HTMLVideoElement>(null);
  const [paused, setPaused] = useState(false);
  const [landed, setLanded] = useState(false);

  useEffect(() => {
    const v = ref.current;
    if (!v) return;
    v.muted = true;
    v.defaultMuted = true;

    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const sync = () => setPaused(v.paused);
    const onTime = () => {
      if (v.currentTime >= TITLE_AT) setLanded(true);
    };
    const onEnd = () => {
      v.currentTime = LOOP_START;
      v.play().catch(sync);
    };
    v.addEventListener("play", sync);
    v.addEventListener("pause", sync);
    v.addEventListener("timeupdate", onTime);
    v.addEventListener("ended", onEnd);
    // Film introuvable ou bloqué : le titre tout de suite, sur l'image fixe.
    const onFail = () => setLanded(true);
    v.addEventListener("error", onFail, true);

    let timer = 0;
    let start = 0;
    if (reduce) {
      start = window.setTimeout(() => setLanded(true), 0);
    } else {
      let seen = false;
      try {
        seen = sessionStorage.getItem(SEEN_KEY) === "1";
        sessionStorage.setItem(SEEN_KEY, "1");
      } catch {}
      // Déjà vu pendant cette visite : on arrive directement sur la boucle lente.
      if (seen) {
        v.currentTime = LOOP_START;
        start = window.setTimeout(() => setLanded(true), 0);
      }
      v.preload = "auto";
      v.play().catch(() => {
        sync();
        setLanded(true);
      });
      // Réseau lent : si rien n'a bougé après 2,5 s, le titre n'attend pas.
      timer = window.setTimeout(() => {
        if (v.currentTime === 0) setLanded(true);
      }, v.networkState === HTMLMediaElement.NETWORK_NO_SOURCE ? 0 : 2500);
    }
    const first = window.setTimeout(sync, 0);

    return () => {
      window.clearTimeout(timer);
      window.clearTimeout(first);
      window.clearTimeout(start);
      v.removeEventListener("play", sync);
      v.removeEventListener("pause", sync);
      v.removeEventListener("timeupdate", onTime);
      v.removeEventListener("ended", onEnd);
      v.removeEventListener("error", onFail, true);
    };
  }, []);

  const toggle = useCallback(() => {
    const v = ref.current;
    if (!v) return;
    if (v.paused) v.play().catch(() => setPaused(true));
    else {
      v.pause();
      setLanded(true);
    }
  }, []);

  return (
    <section aria-label={h.heroRegion} className="bj-film bg-beto-ink text-beto-offwhite" data-landed={landed ? "" : undefined}>
      <div className="bj-film-stage" aria-hidden="true">
        <div className="bj-film-frame">
          <picture>
            <source media="(max-width: 760px)" srcSet="/videos/accueil/film-affiche-720.jpg" />
            <img src="/videos/accueil/film-affiche.jpg" alt="" width={1080} height={1350} fetchPriority="high" />
          </picture>
          <video ref={ref} data-hero-video="" muted playsInline preload="metadata" disablePictureInPicture tabIndex={-1}>
            <source src="/videos/accueil/film-720.mp4" type="video/mp4" media="(max-width: 760px)" />
            <source src="/videos/accueil/film.mp4" type="video/mp4" />
          </video>
        </div>
      </div>
      <p className="sr-only">{h.heroVideoLabel}</p>

      <div className="bj-gutter bj-film-content">
        <h1 className="bj-film-head">
          <span className="bj-eyebrow bj-eyebrow-light bj-film-eyebrow">{h.heroEyebrow}</span>{" "}
          <span className="bj-serif bj-film-title text-beto-offwhite">
            <Rich text={h.heroTitle} lang={language} emClassName="text-beto-gold-light" />
          </span>
        </h1>
        <div className="bj-film-foot">
          <p className="bj-film-sub text-pretty">
            <T text={h.heroBody} />
          </p>
          <div className="bj-film-cta">
            <Link href={LINKS.form} className="bj-btn bj-btn-gold">
              {c.common.seePrice}
            </Link>
            <Link href={LINKS.book} className="bj-tlink bj-tlink-light">
              {c.common.bookConsultation}
              <ArrowRight />
            </Link>
          </div>
        </div>
      </div>

      <button type="button" className="bj-hero-toggle bj-film-toggle" aria-label={paused ? c.common.playVideo : c.common.pauseVideo} onClick={toggle}>
        {paused ? (
          <svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14" fill="currentColor">
            <path d="M4 2.2v9.6L11.6 7z" />
          </svg>
        ) : (
          <svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="currentColor" strokeWidth="1.5">
            <path d="M4.5 2.5v9M9.5 2.5v9" />
          </svg>
        )}
      </button>

      <ul className="bj-gutter bj-film-trust">
        {h.heroTrust.map((t) => (
          <li key={t}>
            <Check />
            <span>
              <T text={t} />
            </span>
          </li>
        ))}
      </ul>
    </section>
  );
}
